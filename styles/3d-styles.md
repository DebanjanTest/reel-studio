# 3D Video Lineup — Style Sheet, Keywords & Background Worlds (`styles/3d-styles.md`)

> **Pair with [3d-rules.md](3d-rules.md) ONLY.** Everything related to 3D rendering, camera choreography, lighting, PBR keywords, dynamic backgrounds, and the 3 reference reels lives here.
>
> **Gold Benchmarks:**
> - **Technical / Cutaway 3D (default):** **`export/how-turbo-works-v2.mp4`** (`30.0s`, Brushed Steel Engine Bay + particles, voiced `en-US-AndrewNeural`).
> - **Character Comedy / Story 3D (override):** **`export/santas-worst-gift-ever.mp4`** (`53.0s`, 4-character Three.js cast).

---

## 1. The 3 Instagram 3D Reference Benchmarks (`style-reference/3d-references/`)

All 3 reels prove the same rule: **do NOT prompt `"make it look real"`** — name exact 3D techniques so every frame upgrades visibly.

| Reel ID | Creator | Engine & Subject | Specs | Exact Keywords Extracted (Visual Upgrade) |
| --- | --- | --- | --- | --- |
| **`DhcFk55T8Rq`** | `@mridulnanda` | **Three.js** — Snow Rally (12-word progression) | `720×1280`, 30fps, `48.9s` | 1. **`Procedural noise`** (flat white → snow) · 2. **`Normal maps`** (tire tracks pressed in) · 3. **`Roughness map`** (ice shines, rubber doesn't) · 4. **`Ambient occlusion`** (shade under trees) · 5. **`HDRI sky`** (evening sky lighting) · 6. **`Soft shadows`** (forest across road) · 7. **`Planar reflection`** (mirror lake) · 8. **`Subsurface scattering`** (snow glows) · 9. **`Particles`** (snow spray off wheels) · 10. **`Volumetric light`** (headlight beams) · 11. **`Motion blur`** (speed feel) · 12. **`Color grade`** (game → film) |
| **`DhazUU_oXQO`** | `@suyash.tldr` | **Blender** — Kailash Temple at Ellora (6 hero + 7 finish words) | `720×1280`, 30fps, `54.7s` | **Hero 6:** 1. **`Boolean cutting`** (3 deep trenches into rock) · 2. **`Rigid body physics`** (falling stone blocks) · 3. **`Dust simulation`** (impact clouds) · 4. **`Voxel remeshing`** (blocks → solid sculpture) · 5. **`Displacement`** (pillars, statues, elephants) · 6. **`Weathering`** (cracks & 1,200-yr wear). **Finish 7 (verbatim prompt card):** `PBR materials`, `global illumination`, `instancing`, `physical sky at sunrise`, `volumetric fog`, `birds`, `camera path` |
| **`Dhbq6nBR7NV`** | `@aiuniqreate` | **Three.js** — Volcano Rally (10-word progression) | `720×1280`, 30fps, `32.3s` | 1. **`Photogrammetry`** (real scanned cliff rocks) · 2. **`High-poly models`** (real car parts, roll cage, exhaust) · 3. **`Ridged noise`** (cone → rugged volcano) · 4. **`HDRI lighting`** (real sky lights everything) · 5. **`Shadow maps`** (grounds every wheel) · 6. **`Edge wear`** (rust, chips, dirt) · 7. **`Volumetric smoke`** (erupting ash plume) · 8. **`Skid decals`** (tire marks left on dirt) · 9. **`Instanced particles`** (dirt flying off tires) · 10. **`Motion blur + color grade`** (toy → movie) |

**Verbatim Reference Prompt Pattern (`DhazUU_oXQO` at `00:50`):**
> *"Build [subject] in Blender, carved/assembled [how]. Use **boolean cutting**, **rigid body physics**, a **dust simulation**, **voxel remeshing**, **displacement** and **weathering**. Finish it with **PBR materials**, **global illumination**, **instancing**, a **physical sky at sunrise**, **volumetric fog**, **birds** and a **camera path**."*

---

## 2. Master 3D Keyword Bank (Inject Into Every Frame Prompt & Scene Spec)

### A. Camera Movements & Framing *(Use a distinct move every 3–5s)*
- **Top-down / Overhead:** `top-down camera`, `bird's-eye view`, `nadir drone drop`, `orthographic plan view`
- **Face / Detail Zoom:** `face zoom`, `extreme close-up (ECU)`, `crash zoom`, `macro push-in`, `tight hero close-up (CU)`
- **Depth & Motion:** `dolly-in / push-in`, `dolly-out / pull-back`, `dolly zoom (vertigo)`, `tracking / trucking shot`, `360° orbit / arc shot`, `crane / boom rise`, `lateral parallax sweep`, `low-angle hero reveal`, `worm's-eye view`, `whip pan transition`, `Dutch tilt / subtle roll`, `over-the-shoulder (OTS)`, `POV fly-through`, `camera path spline`, `handheld micro-shake`
- **Shot Sizes:** `establishing wide shot (EWS)`, `full shot (WS)`, `medium shot (MS)`, `cowboy shot`, `close-up (CU)`, `extreme close-up (ECU)`

### B. Lens, Focus & Depth of Field *(Kills flat CGI look)*
- `background blurred`, `shallow depth of field (DoF)`, `creamy bokeh`, `rack focus` (foreground → hero → background), `tilt-shift miniature`
- Focal lengths: `16mm ultra-wide` (epic scale), `24mm wide` (action/architecture), `35mm cinematic`, `50mm natural`, `85mm portrait/product compression`, `100mm macro`
- Optics: `anamorphic lens`, `aperture_fstop` (`f/1.4`–`f/2.8` for blurred bg, `f/8` for deep vista), `aperture_blades` (`7` hexagonal/heptagonal bokeh), `focus_object`, `focus_distance`, `hyperfocal deep focus`, `subtle lens flare`, `halation`

### C. Geometry, Sculpting & Destruction *(No bare boxes or cones)*
- *From the 3 refs:* `boolean cutting`, `voxel remeshing`, `rigid body physics`, `displacement`, `high-poly models`, `photogrammetry`, `instancing`, `edge wear`, `weathering`
- *Technical additions:* beveled edges / chamfers, panel seams, bolts/rivets/greebles, `LatheGeometry` (turbines/vessels/shafts), `ExtrudeGeometry` (brackets/gears/ribs), `TubeGeometry` (pipes/cables/hoses), micro-displacement, surface erosion, fracture debris, procedural rock/bark variation, contact bevels

### D. Materials, Maps & PBR Shading
- *From the 3 refs:* `procedural noise`, `ridged noise`, `normal maps`, `roughness map`, `ambient occlusion`, `subsurface scattering (SSS)`, `PBR materials`, `edge wear`, `weathering`
- *Three.js `MeshPhysicalMaterial` & shader additions:* `clearcoat` + `clearcoatRoughness` (car paint, wet metal, varnish), `sheen` (fabric, velvet, brushed dust), `transmission` + `ior` + `thickness` (glass, water, lenses, oil), `iridescence` (heat-blued titanium, oil slicks, bubbles), `metalness`, `roughness`, `bump/height map`, `emissive` internals, `SSAO` (Screen Space Ambient Occlusion), Cook-Torrance specular, anisotropy (brushed steel), procedural FBM/Worley/Voronoi noise

### E. Lighting, Reflections & Sky
- *From the 3 refs:* `HDRI sky`, `HDRI lighting`, `global illumination`, `physical sky at sunrise`, `soft shadows`, `shadow maps`, `planar reflection`
- *Cinematography additions:* three-point lighting (**key + fill + rim/back light**), `chiaroscuro / low-key` (dramatic contrast), `high-key` (bright studio/daylight), `practical lighting` (lamps, furnaces, screens, headlights), color temperature in Kelvin (`2700K` warm tungsten, `3500K` golden sunrise, `5600K` daylight, `7500K` alpine overcast), `Area Light / RectAreaLight` softboxes, `PMREMGenerator` IBL, `LightProbe`, bounce light, specular edge separation

### F. Atmosphere, Weather & VFX Particles
- *From the 3 refs:* `volumetric fog`, `volumetric light` (god rays / headlight beams), `volumetric smoke` (ash plumes), `dust simulation`, `particles`, `instanced particles`, `skid decals`, `birds` (ambient life)
- *Additions:* `FogExp2` exponential depth haze, floating dust motes, sparks & embers, steam/exhaust plumes, heat shimmer, rain streaks, snow spray, flying grit/debris, airborne ash, animated water ripples, cloud shafts, distant atmospheric scattering

### G. Post-Processing & Color Grading
- *From the 3 refs:* `motion blur`, `color grade`
- *Additions:* `UnrealBloomPass` (controlled glow on emissives/highlights), `BokehPass` (real DoF blur), ACES Filmic tone mapping, Z-depth compositor pass, subtle film grain, gentle edge vignette, micro chromatic aberration on fast whip pans, split-tone palettes (`teal & orange`, `warm amber & slate`, `cool alpine blue & golden sun`, `terracotta & desert haze`, `emerald & brushed brass`)

---

## 3. Three.js, Blender `bpy` & Python 3D Library Keyword Map

| Concept | Three.js (`r147` UMD / `r188` ESM) | Blender `bpy` (`5.3.1`) | Python 3D Ecosystem *(for ref / scripts)* |
| --- | --- | --- | --- |
| **Camera & Lens** | `PerspectiveCamera(fov, aspect, near, far)` | `cam_data.lens`, `sensor_width`, `clip_start`/`clip_end` | **PyVista** eye/focal/viewup · **Manim** `ThreeDScene` camera frame · **ModernGL** `glm` view-proj |
| **Depth of Field / Blur Bg** | `BokehPass` (`EffectComposer`) | `dof.use_dof`, `focus_object`, `focus_distance`, `aperture_fstop`, `aperture_blades` | **ModernGL** depth-texture fragment blur |
| **PBR Surface** | `MeshStandardMaterial` / `MeshPhysicalMaterial` (`clearcoat`, `sheen`, `transmission`, `ior`, `thickness`, `iridescence`) | `ShaderNodeBsdfPrincipled` (`Base Color`, `Metallic`, `Roughness`, `IOR`) | **Trimesh** glTF 2.0 metallic-roughness · **PyVista** PBR scalar/texture |
| **Procedural Noise / Bump** | GLSL FBM / ridged noise, `normalMap`, `roughnessMap`, `aoMap`, `bumpMap` | `ShaderNodeTexNoise` (`Scale`, `Detail`) → `ShaderNodeBump` → `Normal` | **Taichi** GPU parallel noise/voxel kernels |
| **HDRI / Sky / IBL** | `PMREMGenerator`, `scene.environment`, `LightProbe` | `ShaderNodeTexSky` (`HOSEK_WILKIE` / `PREETHAM`, `sun_elevation`, `sun_rotation`) | **Pyrender** environment/IBL |
| **Lights & Shadows** | `DirectionalLight` (shadow map), `SpotLight`, `PointLight`, `RectAreaLight`, `PCFSoftShadowMap` | `AREA`, `SUN`, `POINT`, `SPOT` (`energy`, `size`, `use_temperature`, `temperature` K) | **PyVista** / **Pyrender** directional, point, spot |
| **Atmosphere / Fog** | `THREE.FogExp2`, custom volumetric cone shader, `InstancedMesh` particles | `ShaderNodeVolumeScatter` (`Density`, `Anisotropy`) → World `Volume` | **Taichi** fluid/dust/rigid-body particle sims |
| **Post / Depth Pass** | `EffectComposer`, `UnrealBloomPass`, `ACESFilmicToneMapping` | `CompositorNodeRLayers` → `Depth` → `CompositorNodeMapValue` → `OutputFile` | **ModernGL** SSAO (depth + normal pass) & custom GLSL |

---

## 4. 10 Dynamic Detailed Background Worlds *(Rotate — Never Repeat Consecutive Exports)*

> Pick a **different** world from the previous 3D export. Never default to empty flat dark-navy `#0B0E1A`. Every world specifies **Foreground + Midground + Background + Sky + Lighting + Atmosphere + Surface Detail**.

| # | World Name | Foreground Framing | Midground Hero Stage | Background & Horizon | Sky, Lighting & Atmosphere | Best For |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Alpine Snow Pass** *(ref: `DhcFk55T8Rq`)* | Out-of-focus snow spray, pine tips, frost rim | Rutted snow road w/ pressed normal-map tracks, mirror ice lake | Jagged granite peaks, dense instanced spruce forest | Evening `HDRI sky`, low golden rim sun, `soft shadows`, `SSS` snow glow, `volumetric` headlight beams | Vehicles, traction, thermal, winter physics |
| 2 | **Volcanic Canyon** *(ref: `Dhbq6nBR7NV`)* | Dust grit, dark basalt boulders, exhaust heat haze | Cracked desert track w/ `skid decals` & photogrammetry rocks | Towering `ridged noise` volcano erupting `volumetric smoke` | Harsh `5600K` desert sun, deep `shadow maps`, dusty amber haze, teal-orange grade | Engines, combustion, pressure, extremes |
| 3 | **Carved Sandstone Quarry** *(ref: `DhazUU_oXQO`)* | Falling chips, cliff ledge framing, swirling dust | Hand-carved terraced monolith, chiseled relief, edge-worn cracks | Deep vertical cliff trench, scrub plateau, circling `birds` | `Physical sky at sunrise` (`3500K`), bounce GI, subtle `volumetric fog` | Architecture, history, civil engineering, geology |
| 4 | **Brushed Steel Engine Bay** *(bench: `how-turbo-works-v2.mp4`)* | Out-of-focus hoses, oil sheen, warm spark streaks | Riveted steel bench, grated deck, glowing cutaway exhaust pipes | Factory bay rafters, gantry crane, overhead sodium lamps | Dual contrast: warm `3200K` amber sodium + cool `7000K` steel rim, `SSAO` crevices, heat shimmer | Turbos, pistons, rockets, manufacturing |
| 5 | **Sunlit Maker Workshop** | Blurring calipers, wood shavings, brass fittings | Warm oak workbench w/ grain/scratches, vice, tools, blueprint sheet | Pegboard wall, shelving, sunlit frosted window casting shafts | Bright morning window key light + warm desk lamp practical, floating dust motes | Household mechanisms, gadgets, optics, audio |
| 6 | **Clean Aero Studio Cyclorama** | Floating subtle telemetry pins, glass rail edge | Matte light-stone curved infinity sweep (`#DFDDD6`) w/ soft contact shadow | Seamless curved gradient wall, subtle structural grid ribs | Soft overhead `RectAreaLight` softboxes, crisp `clearcoat` highlights, high-key grade | Electronics, chips, phones, clean product tech |
| 7 | **High-Altitude Sky / Runway** | Winglet / passing cloud wisps, condensation streaks | Wet concrete tarmac or sunlit cloud deck w/ specular reflections | Distant curved horizon, mountain ridge, billowing cumulus clouds | Crisp `6000K` high-altitude sun, Rayleigh blue sky dome, atmospheric scattering | Aviation, jets, satellites, weather, Wi-Fi/RF |
| 8 | **Golden-Hour Coastal Pier / Ocean** | Mist droplets, wet weathered timber rail | Wet asphalt/decking with `planar reflection`, salt-crusted steel | Swelling procedural wave horizon, distant bridge/lighthouse | Low golden sun (`3000K`) skipping off waves, warm-cool horizon haze, gulls/`birds` | Fluid dynamics, ships, waves, sonar, energy |
| 9 | **Warm Tungsten Science Lab** | Blurred glassware edges, brass microscope tube | Slate lab bench, ceramic tiles, copper coils, glowing emitter glass | Brick/tile back wall, glass cabinet silhouettes, subtle steam | Warm `2900K` practical tungsten lamp + cool cyan instrument fill, `transmission` glass, motes | Electricity, batteries, chemistry, physics, quantum |
| 10 | **Deep Forest / Botanical Clearing** | Out-of-focus ferns, drifting pollen, leaf silhouettes | Mossy boulder floor, damp soil, scattered twigs, dappled shade | Layered pine/oak trunks fading into misty blue-green depth | Dappled canopy sunbeams (`volumetric light`), `SSS` leaves, cool mist + warm sun shafts | Biology, ecosystems, biomimicry, materials |

---

## 5. Mandatory Scene / Frame Prompt Template

Populate **every** bracket before writing `scene3d.js`, calling Blender `bpy`, or prompting `image-generator` thumbnails:

```text
[SHOT # | TIME] [SHOT SIZE] + [CAMERA MOVEMENT] + [LENS & DoF (e.g., 50mm, f/2.0, background blurred, bokeh)]
SUBJECT: [exact multi-part assembly, high-poly details, bevels, motion, state change]
GEOMETRY & WEAR: [boolean cutting / voxel remeshing / LatheGeometry / ExtrudeGeometry / displacement / edge wear / weathering / instancing]
MATERIALS (PBR): [procedural noise / ridged noise / normal maps / roughness map / AO / SSS / clearcoat / transmission / iridescence + exact textures]
WORLD (#1-10): [distinct background world]
  - Foreground: [framing elements + depth blur]
  - Midground: [floor/surface receiving shadows + decals/tracks]
  - Background: [horizon, distant structures/peaks, ambient life like birds/steam/clouds]
LIGHTING & SKY: [HDRI sky / physical sky at K / key+fill+rim / soft shadow maps / global illumination / planar reflection / practicals]
ATMOSPHERE & VFX: [volumetric fog / volumetric light / volumetric smoke / dust simulation / instanced particles / sparks / steam]
POST & GRADE: [motion blur / UnrealBloomPass / ACES tone map / color grade palette / subtle grain]
AVOID: flat boxes, single-color void, bare unshaded primitives, repeated previous background, blurry foreground subject.
```

**Filled Example (Engine Bay Cutaway Beat):**
> `SHOT 02 | 04-09s | Medium close-up, slow dolly-in with subtle parallax sweep, 50mm anamorphic lens, f/2.2, background blurred with warm bokeh.`
> `SUBJECT: Precision cutaway turbocharger turbine housing revealing curved LatheGeometry impeller blades spinning at high speed with glowing orange exhaust streaks.`
> `GEOMETRY & WEAR: High-poly beveled flanges, bolt heads, cast-iron exhaust displacement, subtle edge wear and heat discoloration.`
> `MATERIALS (PBR): Procedural noise brushed aluminum, normal-mapped cast iron, roughness contrast between matte soot and mirror oil-slick shaft, iridescence heat-bluing on steel, AO in blade roots.`
> `WORLD (#4 Brushed Steel Engine Bay): FG out-of-focus braided steel hoses; MG riveted gunmetal bench with oil decals and soft shadow maps; BG steel rafters, gantry crane, glowing sodium bay lamps.`
> `LIGHTING & SKY: Warm 3200K sodium overhead key light, cool 7000K steel rim light separating blade edges, strong practical orange glow from exhaust manifold.`
> `ATMOSPHERE & VFX: Volumetric exhaust haze, instanced spark & hot-gas particles, subtle heat shimmer.`
> `POST & GRADE: Controlled motion blur on blade tips, subtle UnrealBloomPass on glowing manifold, ACES filmic tone map, warm amber vs slate-blue color grade.`

---

## 6. 3D Variants & `scene3d.js` Engine Stack *(Relocated from `01-style-catalog.md` & `02-3d-module.md`)*

### Active 3D Variants
- **`style-4-cinematic-3d` *(default 3D explainer)*:** Full-bleed procedural `Three.js` cutaway + PBR + particles + dynamic World `#1–10` + dark-glass lower-third HUD (`>= 28px`, topic accent). Benchmark: `export/how-turbo-works-v2.mp4`.
- **`style-6-stylized-3d-character` *(character comedy / story override)*:** Reusable rounded 3D character rigs, expressive acting, practical warm lighting, close-up reaction cuts, clean minimal lower-third. Benchmark: `export/santas-worst-gift-ever.mp4`.

### Archived / Explicit-Override 3D Variants (`style-reference/old References/`)
- **`style-3-3d-diorama-2d-chars`:** Lit 3D backdrop diorama + expressive 2D SVG/HTML character layer, whip-pan transitions, bold black-stroked white captions w/ yellow emphasis (`DgkEaDMuoXd.mp4`).
- **`style-5-retro-kinetic-tv`:** High-speed 3D fly-through past glowing CRT TVs & neon rails, screen-embedded giant headlines (`Dg-igmdo63p.mp4`).
- **`style-7-game-art-pack`:** Selectable sub-themes (`pixel-light`, `cel-shaded`, `realistic-3d`, `hand-painted`, `voxel-blocks`, `neon-lines`, `8bit-console`, `strategy-map`, `90s-3d-game`, `green-lcd`; `DhJsgsZwLIv.mp4`).

### 5-Layer `assets/scene3d.js` Architecture (HyperFrames Three.js `r147`)
1. **`CONFIG`:** World ID (`#1–10`), palette, lens FOV (`38–45°`), fog density, beat timestamps.
2. **`setupStage()`:** `THREE.FogExp2` matched to world sky, 3-point lighting (`Ambient`/`Hemisphere` + shadow-casting `DirectionalLight` + rim `PointLight`/`SpotLight` + practicals), textured ground/world layers (`receiveShadow = true`).
3. **`buildModels()`:** Composite multi-part assemblies (`LatheGeometry`, `ExtrudeGeometry`, `TubeGeometry`, bevels, procedural `CanvasTexture` normal/roughness/noise maps, `MeshPhysicalMaterial`/`MeshStandardMaterial` — never bare primitives!).
4. **`updateParticles(t)`:** Deterministic `InstancedMesh` / `Points` airflow, snow, sparks, dust, smoke, or birds driven purely by `t` + `hash01(i)`.
5. **`updateCamera(t)`:** Smoothly interpolated splines combining shot grammar from §2A (`dolly-in`, `orbit`, `top-down`, `face zoom`, `crane`) + `Box3` subject framing inside the 9:16 portrait frustum.

**HyperFrames Registry 3D Blocks (check before hand-building):** `exploded-stack`, `extruded-logo`, `code-3d-extrude`, `camera-dolly-zoom`, `cosmic-orb`, `cuboid-carousel`.
