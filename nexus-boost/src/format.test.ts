import { expect, test } from "vitest";
import { cleanCpu, ghz, niceMax, num, segments, speed } from "./format";

test("sin dato no se inventa un número", () => {
  expect(num(null)).toBeNull();
  expect(num(NaN)).toBeNull();
  expect(ghz(undefined)).toBeNull();
  expect(speed(null)).toBeNull();
});
test("unidades", () => {
  expect(ghz(4700)).toBe("4,70 GHz");
  expect(speed(2500)).toBe("2,5 Gbps");
  expect(speed(94.3)).toBe("94 Mbps");
});
test("nombre de CPU", () => {
  expect(cleanCpu("Intel(R) Core(TM) i7-9700K CPU @ 3.60GHz")).toBe("Intel Core i7-9700K");
  expect(cleanCpu("AMD Ryzen 7 7800X3D 8-Core Processor")).toBe("AMD Ryzen 7 7800X3D");
});
test("ejes y huecos", () => {
  expect(niceMax(0)).toBe(1);
  expect(niceMax(37)).toBe(50);
  expect(niceMax(100)).toBe(100);
  expect(segments([1, 2, null, null, 3])).toEqual([[[0, 1], [1, 2]], [[4, 3]]]);
  expect(segments([null])).toEqual([]);
});
