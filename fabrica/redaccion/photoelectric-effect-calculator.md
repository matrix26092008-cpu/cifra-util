---
tema: calc-efecto-fotoelectrico-us
titulo: Photon frequency and the energy of the ejected electron
h1: Photoelectric effect calculator: electron kinetic energy
titulo_seo: Photoelectric Effect Calculator: KE, Work Function, f0
descripcion: See how photon frequency sets the kinetic energy of emitted electrons. Find work function, threshold frequency and stopping voltage from your data.
entradilla: Enter the light by wavelength or frequency and describe the metal. The calculator tells you whether electrons come out and with how much energy.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Shine light on a metal and electrons may leave the surface. What decides it is the energy carried by each photon, which is proportional to frequency. The bookkeeping is short:

**KE max = h·f − W**

W is the work function, the minimum energy needed to free an electron. If h·f is smaller than W, nothing is emitted.

### A straight-line relationship

Above the threshold, each extra bit of frequency adds the same extra energy to the fastest electrons. That is a line with slope h, crossing zero at f₀ = W/h.

With a work function of 2 eV and light at 1000 THz, the maximum kinetic energy is **2.14 eV** and the threshold sits at 483.60 THz.

If you know the threshold instead, use it directly: for f₀ = 500 THz, the work function is 2.07 eV. Light at 1200 THz then ejects electrons with up to 2.89 eV, while light at exactly 500 THz leaves them with 0.00 eV to spare.

### Stopping voltage and joules

A reverse voltage that just halts the fastest electrons equals their energy in eV, expressed in volts. The calculator shows it beside the energy.

Work functions given in joules are fine too. For one test surface entered in joules with 200 nm light, the tool converts W to 3.99 eV, finds photons of 6.20 eV and returns 2.20 eV.

### Common traps

- Entering wavelength where frequency is expected. Longer wavelength means less energy, not more.
- Expecting brighter light to make faster electrons. Intensity does not appear in the energy equation at all.
- Reading the result as the energy of every electron. It is an upper bound.

### Limits of the model

This is the single-photon picture for a clean surface. Real samples oxidize, work functions vary with preparation, and electrons can lose energy before escaping. The tool does not estimate current or the number of electrons, and at very high photon energies other processes join in.
