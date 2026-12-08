# Low-poly studio (offline renderer, 0 credits, no network)
Used by the mystery series when the scheduled run cannot reach OpenArt images (no cloud browser).
`python3 tools/lowpoly/render.py <scene.json | dir with scene*.json> [out dir]` -> PNG 1080x1350 (2x supersampled, bloom, teal/amber grade, vignette, grain).
three.js r170 is vendored (three.module.min.js, MIT, see THREE_LICENSE.txt). Chromium comes from Playwright.

## Look that works (see example_hallway.json)
Silhouette noir: dark faceless figures, ONE strong back/key light (spot with shadow:true) + fog, a red or teal accent light, camera at chest height 3-5 m away.
Avoid face close-ups (figures are simple mannequins). For detail shots use props (keys, door, puddle, drops, phone glow) close to camera.
Always Read the PNG and fix lighting (too dark -> raise spot intensity / mood.exposure; flat -> fewer lights, more fog).

## Scene JSON
- env: hallway | room | elevator | stairwell | basement | street | lobby | none ; env_opts: hallway {width,length,exit,sconce,lamp}, room {window,door,bed,shelf,plant: false to hide}
- camera: {pos:[x,y,z], look:[x,y,z], fov, roll}   (hallway runs along -z from z=4; room centre ~[0,*,-1]; elevator inside x±0.85, z 0..-1.6)
- mood: {fog .05, exposure .9, ambient .14, fog_color, sky, ground} ; grade: {bloom 1, teal 1, vignette .75, grain 1}
- figures: [{pos:[x,z], y, rot(deg), h(m), build: male|female|hooded, pose: stand|reach|stop|hold|point|knock|sit|phone,
            prop: keys|flashlight|clipboard|phone, color, pants, skin, hair: short|ponytail|none, hair_color, head(deg turn), head_tilt, badge, wet}]
- silhouettes: [{pos:[x,y,z], rot, color, power, w, h, figure:{...}}]  black figure in a glowing panel (A/B dilemma frames)
- props: door{pos,rot,gap,gap_color,color} sconce{pos,rot,power} lamp{pos,power,color} exit{pos} plant bed{rot} window{rot,w,h} key{pos,rot}
         box{size:[w,h,d],pos,color,rough,metal,rot,facet} glow{size,pos,color,power} puddle{pos,r} drops{pos,n,fall}
- lights: [{type: point|spot|dir, pos, target, color, intensity, dist, angle, penumbra, shadow}]
- seed (int) for facet randomness.
