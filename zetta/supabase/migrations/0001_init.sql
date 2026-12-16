-- ZETTA · Migración inicial
-- Regla general de seguridad:
--   * RLS activado en TODAS las tablas.
--   * El usuario solo LEE sus propias filas.
--   * El usuario solo ESCRIBE directamente lo que no da ventaja en el juego
--     (comidas, peso, series del gimnasio, mensajes al entrenador).
--   * Rango, racha, monedas, check-ins, suscripción, invitaciones y consumo de IA
--     solo los escribe el servidor (service role) o funciones SECURITY DEFINER.

create extension if not exists pgcrypto;

-- ─────────────────────────────────────────────────────────────
-- 1. Configuración del juego (todo ajustable sin tocar código)
-- ─────────────────────────────────────────────────────────────
create table public.game_config (
  key         text primary key,
  value       jsonb not null,
  description text,
  updated_at  timestamptz not null default now()
);

insert into public.game_config (key, value, description) values
('tiers', '[
  {"id":0,"name":"Hierro",   "divisions":[5,5,5,5]},
  {"id":1,"name":"Cobre",    "divisions":[8,8,8,8]},
  {"id":2,"name":"Bronce",   "divisions":[12,12,15,17]},
  {"id":3,"name":"Plata",    "divisions":[20,20,20,20]},
  {"id":4,"name":"Oro",      "divisions":[35,40,45,50]},
  {"id":5,"name":"Platino",  "divisions":[60,65,70,75]},
  {"id":6,"name":"Diamante", "divisions":[85,90,95,100]},
  {"id":7,"name":"Maestro",  "divisions":[110,120,130,140]},
  {"id":8,"name":"Élite",    "divisions":[410]},
  {"id":9,"name":"Leyenda",  "divisions":[]}
]', 'Días cumplidos por división, de la 4 (más baja) a la 1. Élite tiene una sola barra.'),
('nutrition_margin_pct',        '10',  'Margen ± de calorías y proteína para que el día cuente'),
('max_completed_per_week',      '6',   'Máximo de días cumplidos que cuentan por semana'),
('promise_min_days',            '2',   null),
('promise_max_days',            '6',   null),
('promise_change_every_days',   '30',  'Cada cuánto se puede cambiar la promesa semanal'),
('wildcards_per_month',         '1',   'Comodines por mes (no acumulables)'),
('nutrition_penalty_from_tier', '5',   'Desde este rango (5 = Platino) fallar la nutrición resta 1 día'),
('promotion_fail_keep_pct',     '75',  'Progreso que se conserva si falla la semana de ascenso'),
('placement_max',               '{"tier":3,"division":4}', 'Colocación inicial máxima (Plata 4)'),
('progress_bonus_pct',          '{"none":0,"slight":0,"clear":25,"very_clear":50}', null),
('progress_review_min_days',    '28',  null),
('progress_bonus_max_divisions_per_month', '1', null),
('daily_job_local_time',        '"00:05"', 'Hora local a la que se cierra el día anterior'),
('ai_daily_limits',             '{"meal_photo":15,"plan":5}', 'Límites diarios por usuario'),
('coins_rewards', '{
  "day_completed":20, "side_mission":5, "division_up":50, "tier_up":200,
  "achievement":100, "duel_win":75, "referral":300
}', 'Monedas Z ganadas por acción'),
('wheel_segments', '[
  {"amount":5,  "weight":30},
  {"amount":10, "weight":25},
  {"amount":20, "weight":20},
  {"amount":35, "weight":12},
  {"amount":50, "weight":8},
  {"amount":100,"weight":4},
  {"amount":250,"weight":1}
]', 'Ruleta diaria gratuita. Peso = probabilidad relativa');

-- ─────────────────────────────────────────────────────────────
-- 2. Perfil del operador
-- ─────────────────────────────────────────────────────────────
create type public.operator_class as enum ('tanque','asalto','explorador','equilibrio');
create type public.goal as enum ('ganar_musculo','perder_grasa','mantener','rendimiento');

create table public.profiles (
  id                     uuid primary key references auth.users(id) on delete cascade,
  nickname               text unique check (char_length(nickname) between 3 and 20),
  birthdate              date,
  sex                    text check (sex in ('hombre','mujer')),
  height_cm              numeric(5,1) check (height_cm between 120 and 230),
  timezone               text not null default 'Europe/Madrid',
  operator_class         public.operator_class,
  goal                   public.goal,
  intake                 jsonb,          -- perfil estructurado del cuestionario (validado con zod)
  intake_confirmed_at    timestamptz,
  promised_days          smallint check (promised_days between 2 and 6),
  training_weekdays      smallint[],     -- 1 = lunes … 7 = domingo; tamaño = promised_days
  promise_changed_at     timestamptz,
  health_consent_at      timestamptz,    -- RGPD: datos de salud
  progress_photos_enabled boolean not null default false,
  progress_photos_consent_at timestamptz,
  sound_enabled          boolean not null default true,
  haptics_enabled        boolean not null default true,
  equipped_avatar_id     text,
  equipped_wallpaper_id  text,
  active_session_id      uuid,           -- sesión única: claim session_id del JWT
  referral_code          text unique not null default lower(substr(replace(gen_random_uuid()::text,'-',''),1,8)),
  referred_by            uuid references public.profiles(id),
  created_at             timestamptz not null default now(),
  updated_at             timestamptz not null default now(),
  constraint weekdays_match check (
    training_weekdays is null or cardinality(training_weekdays) = promised_days)
);

-- Perfil vacío al registrarse
create function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id) values (new.id);
  insert into public.rank_state (user_id) values (new.id);
  insert into public.wallets (user_id) values (new.id);
  return new;
end $$;

-- ─────────────────────────────────────────────────────────────
-- 3. Entrenador IA, planes, objetivos
-- ─────────────────────────────────────────────────────────────
create table public.coach_messages (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  thread     text not null default 'main',   -- 'onboarding' | 'main'
  role       text not null check (role in ('user','assistant')),
  content    text not null check (char_length(content) <= 4000),
  created_at timestamptz not null default now()
);
create index on public.coach_messages (user_id, thread, created_at);

create table public.weekly_plans (
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references public.profiles(id) on delete cascade,
  week_start     date not null,                -- lunes
  routine        jsonb not null,               -- días → ejercicios (series, reps, descanso, carga)
  menu           jsonb not null,               -- días → desayuno/comida/merienda/cena con cantidades
  shopping_list  jsonb not null,
  model          text not null,
  is_active      boolean not null default true,
  created_at     timestamptz not null default now()
);
create unique index weekly_plans_one_active on public.weekly_plans (user_id, week_start) where is_active;

create table public.daily_targets (
  user_id         uuid not null references public.profiles(id) on delete cascade,
  local_date      date not null,
  is_training_day boolean not null,
  kcal            int not null check (kcal between 1200 and 6000),
  protein_g       int not null,
  carbs_g         int not null,
  fat_g           int not null,
  primary key (user_id, local_date)
);

create table public.exercise_logs (
  id           bigint generated always as identity primary key,
  user_id      uuid not null references public.profiles(id) on delete cascade,
  local_date   date not null,
  exercise_key text not null,      -- p. ej. 'sentadilla_barra'
  set_index    smallint not null check (set_index between 1 and 20),
  reps         smallint check (reps between 0 and 100),
  weight_kg    numeric(6,2) check (weight_kg between 0 and 500),
  done         boolean not null default false,
  created_at   timestamptz not null default now(),
  unique (user_id, local_date, exercise_key, set_index)
);

create table public.weight_logs (
  user_id    uuid not null references public.profiles(id) on delete cascade,
  local_date date not null,
  weight_kg  numeric(5,2) not null check (weight_kg between 30 and 300),
  primary key (user_id, local_date)
);

-- ─────────────────────────────────────────────────────────────
-- 4. Recarga (comidas)
-- ─────────────────────────────────────────────────────────────
create table public.meals (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(id) on delete cascade,
  local_date  date not null,
  slot        text not null check (slot in ('desayuno','comida','merienda','cena','extra')),
  source      text not null check (source in ('foto','manual','sugerencia','plan')),
  photo_path  text,                 -- bucket meal-photos
  items       jsonb not null,       -- [{nombre, gramos, kcal, proteina, hidratos, grasas}]
  kcal        int not null check (kcal between 0 and 5000),
  protein_g   numeric(6,1) not null check (protein_g >= 0),
  carbs_g     numeric(6,1) not null check (carbs_g >= 0),
  fat_g       numeric(6,1) not null check (fat_g >= 0),
  ai_estimate jsonb,                -- lo que devolvió la IA antes de que el usuario corrigiera
  created_at  timestamptz not null default now()
);
create index on public.meals (user_id, local_date);

-- ─────────────────────────────────────────────────────────────
-- 5. Check-in de operador (foto en directo) y cierre del día
-- ─────────────────────────────────────────────────────────────
create table public.checkins (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles(id) on delete cascade,
  local_date  date not null,                 -- calculada en el servidor con received_at y timezone
  received_at timestamptz not null default now(),
  photo_path  text not null,
  phash       bit(64) not null,              -- hash perceptual (dHash 64 bits)
  ai_verdict  text check (ai_verdict in ('entreno','no_entreno','dudoso')),
  ai_reason   text,
  status      text not null check (status in ('verificado','pendiente_revision','rechazado')),
  reviewed_by uuid,
  created_at  timestamptz not null default now()
);
-- Solo una verificación válida por día
create unique index checkins_one_per_day on public.checkins (user_id, local_date)
  where status in ('verificado','pendiente_revision');
create index on public.checkins (user_id, received_at desc);

create table public.wildcards (
  user_id    uuid not null references public.profiles(id) on delete cascade,
  month      char(7) not null,               -- 'AAAA-MM'
  used_on    date not null,
  created_at timestamptz not null default now(),
  primary key (user_id, month)
);

create table public.day_results (
  user_id        uuid not null references public.profiles(id) on delete cascade,
  local_date     date not null,
  promised       boolean not null,
  checkin_ok     boolean not null,
  nutrition_ok   boolean not null,
  wildcard_used  boolean not null default false,
  completed      boolean not null,            -- cuenta como día cumplido
  delta_days     int not null default 0,      -- +1, 0, -1 (penalización nutrición)
  streak_broken  boolean not null default false,
  processed_at   timestamptz not null default now(),
  primary key (user_id, local_date)
);

-- ─────────────────────────────────────────────────────────────
-- 6. Rango, racha y eventos (para las animaciones de subida/bajada)
-- ─────────────────────────────────────────────────────────────
create table public.rank_state (
  user_id              uuid primary key references public.profiles(id) on delete cascade,
  tier                 smallint not null default 0 check (tier between 0 and 9),
  division             smallint default 4 check (division between 1 and 4), -- null en Élite/Leyenda
  progress             int not null default 0 check (progress >= 0),
  promotion_week_start date,          -- no nulo = semana de ascenso en curso
  streak               int not null default 0,
  best_streak          int not null default 0,
  total_completed      int not null default 0,
  last_processed_date  date,          -- último día local cerrado por el proceso diario
  placed               boolean not null default false,
  updated_at           timestamptz not null default now()
);

create table public.rank_events (
  id          bigint generated always as identity primary key,
  user_id     uuid not null references public.profiles(id) on delete cascade,
  kind        text not null check (kind in
               ('dia_cumplido','subida_division','subida_rango','bajada','racha_perdida',
                'ascenso_inicio','ascenso_fallido','bonus_progreso','colocacion','penalizacion_nutricion')),
  from_tier   smallint, from_division smallint, from_progress int,
  to_tier     smallint, to_division   smallint, to_progress   int,
  delta_days  int,                     -- días ganados/perdidos que se animan en pantalla
  detail      jsonb,
  seen_at     timestamptz,             -- null = la animación aún no se ha mostrado
  created_at  timestamptz not null default now()
);
create index on public.rank_events (user_id, seen_at) where seen_at is null;

-- ─────────────────────────────────────────────────────────────
-- 7. Logros, temporadas, amigos y duelos
-- ─────────────────────────────────────────────────────────────
create table public.achievements (
  key         text primary key,
  name        text not null,
  description text not null,
  coins       int not null default 100,
  sort        int not null default 0
);
insert into public.achievements (key, name, description, sort) values
('primer_checkin', 'Primer check-in',   'Verifica tu primer entreno con foto en directo', 1),
('racha_7',        'Racha de 7',        '7 días prometidos seguidos sin fallar', 2),
('racha_30',       'Racha de 30',       '30 días prometidos seguidos sin fallar', 3),
('semana_perfecta','Semana perfecta',   'Todos los días prometidos de una semana cumplidos', 4),
('sentadilla_100', '100 kg en sentadilla','Registra una serie de sentadilla con 100 kg', 5),
('primer_duelo',   'Primer duelo',      'Gana tu primer duelo semanal', 6),
('oro',            'Dorado',            'Llega a Oro 4', 7);

create table public.user_achievements (
  user_id     uuid not null references public.profiles(id) on delete cascade,
  key         text not null references public.achievements(key),
  unlocked_at timestamptz not null default now(),
  seen_at     timestamptz,
  primary key (user_id, key)
);

create table public.seasons (
  id        smallint primary key,
  name      text not null,
  starts_on date not null,
  ends_on   date not null,
  badge_key text not null
);

create table public.user_seasons (
  user_id         uuid not null references public.profiles(id) on delete cascade,
  season_id       smallint not null references public.seasons(id),
  days_completed  int not null default 0,
  peak_tier       smallint, peak_division smallint,
  primary key (user_id, season_id)
);

create table public.friendships (
  user_id    uuid not null references public.profiles(id) on delete cascade,
  friend_id  uuid not null references public.profiles(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, friend_id),
  check (user_id <> friend_id)
);

create table public.duels (
  id          uuid primary key default gen_random_uuid(),
  challenger  uuid not null references public.profiles(id) on delete cascade,
  opponent    uuid not null references public.profiles(id) on delete cascade,
  status      text not null default 'pendiente' check (status in ('pendiente','activo','terminado','rechazado')),
  starts_on   date,
  ends_on     date,
  winner      uuid references public.profiles(id),
  created_at  timestamptz not null default now(),
  check (challenger <> opponent)
);

-- ─────────────────────────────────────────────────────────────
-- 8. Fotos de progreso físico (opcionales, muy sensibles)
-- ─────────────────────────────────────────────────────────────
create table public.progress_reviews (
  id              uuid primary key default gen_random_uuid(),
  user_id         uuid not null references public.profiles(id) on delete cascade,
  taken_at        timestamptz not null default now(),
  front_path      text not null,      -- bucket progress-photos, cifradas con AES-GCM en el servidor
  side_path       text not null,
  back_path       text not null,
  weight_kg       numeric(5,2),
  comparable      boolean,
  improvement     text check (improvement in ('ninguna','leve','clara','muy_clara','no_comparable')),
  justification   text,
  bonus_pct       smallint not null default 0,
  health_flag     text,               -- 'imc_bajo' | 'perdida_rapida' → sin bonus + aviso
  created_at      timestamptz not null default now()
);
create index on public.progress_reviews (user_id, taken_at desc);

-- ─────────────────────────────────────────────────────────────
-- 9. Pagos (Lemon Squeezy), webhooks e invitaciones
-- ─────────────────────────────────────────────────────────────
create table public.subscriptions (
  user_id             uuid primary key references public.profiles(id) on delete cascade,
  ls_subscription_id  text unique not null,
  ls_customer_id      text not null,
  variant_id          text not null,
  status              text not null,  -- on_trial | active | paused | past_due | unpaid | cancelled | expired
  trial_ends_at       timestamptz,
  renews_at           timestamptz,
  ends_at             timestamptz,
  customer_portal_url text,
  first_payment_at    timestamptz,
  updated_at          timestamptz not null default now()
);

create table public.webhook_events (
  id           uuid primary key default gen_random_uuid(),
  provider     text not null default 'lemonsqueezy',
  event_name   text not null,
  body_sha256  text unique not null,  -- idempotencia: el mismo cuerpo no se procesa dos veces
  payload      jsonb not null,
  processed_at timestamptz,
  error        text,
  received_at  timestamptz not null default now()
);

create table public.referrals (
  id           uuid primary key default gen_random_uuid(),
  referrer_id  uuid not null references public.profiles(id) on delete cascade,
  referred_id  uuid not null unique references public.profiles(id) on delete cascade, -- un premio por amigo
  status       text not null default 'pendiente' check (status in ('pendiente','premiado','anulado')),
  rewarded_at  timestamptz,
  created_at   timestamptz not null default now(),
  check (referrer_id <> referred_id)                                                  -- no vale tu propio código
);

-- ─────────────────────────────────────────────────────────────
-- 10. Consumo de IA (control de costes)
-- ─────────────────────────────────────────────────────────────
create table public.ai_usage (
  id            bigint generated always as identity primary key,
  user_id       uuid not null references public.profiles(id) on delete cascade,
  kind          text not null check (kind in ('meal_photo','checkin','plan','coach','suggestion','progress')),
  model         text not null,
  input_tokens  int not null default 0,
  output_tokens int not null default 0,
  cache_read_tokens int not null default 0,
  local_date    date not null,
  created_at    timestamptz not null default now()
);
create index on public.ai_usage (user_id, kind, local_date);

-- ─────────────────────────────────────────────────────────────
-- 11. Economía: monedas Z, tienda, inventario y ruleta diaria
--     (las monedas solo se GANAN jugando; no se compran con dinero real)
-- ─────────────────────────────────────────────────────────────
create table public.wallets (
  user_id    uuid primary key references public.profiles(id) on delete cascade,
  balance    int not null default 0 check (balance >= 0),
  updated_at timestamptz not null default now()
);

create table public.coin_transactions (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  amount     int not null check (amount <> 0),       -- + gana, - gasta
  reason     text not null,                           -- 'ruleta','dia_cumplido','compra',...
  ref        text,                                    -- id relacionado (evita pagos dobles)
  created_at timestamptz not null default now(),
  unique (user_id, reason, ref)
);

create table public.shop_items (
  id         text primary key,                        -- 'avatar_vortex', 'fondo_neon_rain'
  kind       text not null check (kind in ('avatar','fondo','marco','titulo')),
  name       text not null,
  rarity     text not null check (rarity in ('comun','raro','epico','legendario')),
  price      int  not null check (price > 0),
  min_tier   smallint not null default 0,             -- p. ej. solo desde Oro
  asset_path text not null,
  active     boolean not null default true,
  sort       int not null default 0
);

create table public.inventory (
  user_id     uuid not null references public.profiles(id) on delete cascade,
  item_id     text not null references public.shop_items(id),
  acquired_at timestamptz not null default now(),
  primary key (user_id, item_id)
);

create table public.daily_spins (
  user_id    uuid not null references public.profiles(id) on delete cascade,
  local_date date not null,
  amount     int not null,
  segment    smallint not null,
  created_at timestamptz not null default now(),
  primary key (user_id, local_date)                   -- una tirada al día
);

-- Suma o resta monedas de forma atómica e idempotente (solo servidor)
create function public.grant_coins(p_user uuid, p_amount int, p_reason text, p_ref text)
returns int language plpgsql security definer set search_path = public as $$
declare v_balance int;
begin
  insert into coin_transactions (user_id, amount, reason, ref)
  values (p_user, p_amount, p_reason, p_ref)
  on conflict (user_id, reason, ref) do nothing;
  if not found then
    select balance into v_balance from wallets where user_id = p_user;
    return v_balance;                                 -- ya aplicado antes
  end if;
  update wallets set balance = balance + p_amount, updated_at = now()
   where user_id = p_user returning balance into v_balance;
  if v_balance is null then raise exception 'wallet_not_found'; end if;
  return v_balance;                                   -- el CHECK impide saldo negativo
end $$;

-- Compra en la tienda: la llama el propio usuario, todo se comprueba aquí dentro
create function public.buy_item(p_item text)
returns int language plpgsql security definer set search_path = public as $$
declare v_user uuid := auth.uid(); v_item shop_items; v_tier smallint;
begin
  if v_user is null then raise exception 'no_auth'; end if;
  select * into v_item from shop_items where id = p_item and active;
  if not found then raise exception 'item_not_found'; end if;
  select tier into v_tier from rank_state where user_id = v_user;
  if v_tier < v_item.min_tier then raise exception 'rank_too_low'; end if;
  if exists (select 1 from inventory where user_id = v_user and item_id = p_item) then
    raise exception 'already_owned';
  end if;
  perform 1 from wallets where user_id = v_user for update;
  insert into inventory (user_id, item_id) values (v_user, p_item);
  return grant_coins(v_user, -v_item.price, 'compra', p_item);
exception when check_violation then
  raise exception 'not_enough_coins';
end $$;

-- ─────────────────────────────────────────────────────────────
-- 12. Clasificación con amigos (solo campos públicos, sin fotos)
-- ─────────────────────────────────────────────────────────────
create function public.friends_leaderboard(p_week_start date)
returns table (user_id uuid, nickname text, tier smallint, division smallint,
               equipped_avatar_id text, week_completed bigint, streak int)
language sql security definer set search_path = public stable as $$
  with circle as (
    select auth.uid() as id
    union select friend_id from friendships where user_id = auth.uid()
  )
  select p.id, p.nickname, r.tier, r.division, p.equipped_avatar_id,
         (select count(*) from day_results d
           where d.user_id = p.id and d.completed
             and d.local_date between p_week_start and p_week_start + 6),
         r.streak
  from circle c
  join profiles p on p.id = c.id
  join rank_state r on r.user_id = p.id
  order by 6 desc, r.tier desc, r.division asc nulls first;
$$;

-- ─────────────────────────────────────────────────────────────
-- 13. Trigger de alta (después de crear las tablas que usa)
-- ─────────────────────────────────────────────────────────────
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ─────────────────────────────────────────────────────────────
-- 14. Row Level Security
-- ─────────────────────────────────────────────────────────────
do $$
declare t text;
begin
  foreach t in array array[
    'game_config','profiles','coach_messages','weekly_plans','daily_targets','exercise_logs',
    'weight_logs','meals','checkins','wildcards','day_results','rank_state','rank_events',
    'achievements','user_achievements','seasons','user_seasons','friendships','duels',
    'progress_reviews','subscriptions','webhook_events','referrals','ai_usage','wallets',
    'coin_transactions','shop_items','inventory','daily_spins']
  loop
    execute format('alter table public.%I enable row level security', t);
  end loop;
end $$;

-- Catálogos públicos para usuarios con sesión (solo lectura)
create policy "leer config"    on public.game_config  for select to authenticated using (true);
create policy "leer logros"    on public.achievements for select to authenticated using (true);
create policy "leer temporadas" on public.seasons     for select to authenticated using (true);
create policy "leer tienda"    on public.shop_items   for select to authenticated using (active);

-- Solo lectura de lo propio (lo escribe el servidor)
do $$
declare t text;
begin
  foreach t in array array[
    'weekly_plans','daily_targets','checkins','wildcards','day_results','rank_state',
    'user_achievements','user_seasons','progress_reviews','subscriptions',
    'ai_usage','wallets','coin_transactions','inventory','daily_spins','rank_events']
  loop
    execute format(
      'create policy "leer lo propio" on public.%I for select to authenticated using (user_id = (select auth.uid()))', t);
  end loop;
end $$;
-- referrals: la ven quien invita y quien fue invitado
create policy "leer mis invitaciones" on public.referrals for select to authenticated
  using (referrer_id = (select auth.uid()) or referred_id = (select auth.uid()));

-- Lectura y escritura de lo propio (no da ventaja en el juego)
do $$
declare t text;
begin
  foreach t in array array['coach_messages','exercise_logs','weight_logs','meals']
  loop
    execute format(
      'create policy "todo lo propio" on public.%I for all to authenticated
         using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()))', t);
  end loop;
end $$;

-- Perfil: leer y editar solo el propio; los campos sensibles los protege el trigger de abajo
create policy "leer mi perfil"   on public.profiles for select to authenticated using (id = (select auth.uid()));
create policy "editar mi perfil" on public.profiles for update to authenticated
  using (id = (select auth.uid())) with check (id = (select auth.uid()));

create function public.protect_profile_fields() returns trigger
language plpgsql as $$
begin
  -- Si la petición viene del navegador (rol authenticated), los campos de juego no se tocan.
  if (nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'role') = 'authenticated' then
    new.active_session_id := old.active_session_id;
    new.referral_code     := old.referral_code;
    new.referred_by       := old.referred_by;
    new.promised_days     := old.promised_days;      -- se cambia por la API (1 vez al mes)
    new.training_weekdays := old.training_weekdays;
    new.promise_changed_at:= old.promise_changed_at;
    new.equipped_avatar_id    := old.equipped_avatar_id;    -- se equipa por la API (comprueba inventario)
    new.equipped_wallpaper_id := old.equipped_wallpaper_id;
  end if;
  new.updated_at := now();
  return new;
end $$;
create trigger profiles_protect before update on public.profiles
  for each row execute function public.protect_profile_fields();

-- Amigos y duelos: ver los que te incluyen
create policy "ver mis amistades" on public.friendships for select to authenticated
  using (user_id = (select auth.uid()) or friend_id = (select auth.uid()));
create policy "ver mis duelos" on public.duels for select to authenticated
  using (challenger = (select auth.uid()) or opponent = (select auth.uid()));

-- webhook_events: sin políticas → solo service role.

grant execute on function public.buy_item(text)               to authenticated;
grant execute on function public.friends_leaderboard(date)    to authenticated;
revoke execute on function public.grant_coins(uuid,int,text,text) from public, anon, authenticated;

-- ─────────────────────────────────────────────────────────────
-- 15. Storage: buckets privados; cada usuario solo su carpeta /<uid>/...
-- ─────────────────────────────────────────────────────────────
insert into storage.buckets (id, name, public) values
  ('meal-photos','meal-photos', false),
  ('checkins','checkins', false),
  ('progress-photos','progress-photos', false)
on conflict (id) do nothing;

-- Las subidas las hace el servidor (comprime, valida, calcula hash y hora).
-- El usuario solo puede LEER lo suyo, y en la app se sirve con URLs firmadas de 60 s.
create policy "leer mis fotos" on storage.objects for select to authenticated
  using (bucket_id in ('meal-photos','checkins','progress-photos')
         and (storage.foldername(name))[1] = (select auth.uid())::text);
