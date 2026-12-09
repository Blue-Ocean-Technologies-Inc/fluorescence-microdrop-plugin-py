## [v3.9.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.9.0) (2026-12-09)

### Feat

- light channels reported by the connected board ([`793df00`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/793df0055abaf4436afc1a3ee84031e8e1b7ca68))

## [v3.8.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.8.0) (2026-10-30)

### Feat

- **controls_ui**: room for the capture table, Discard in the attach dialog ([`2674b9c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2674b9c0d1b4634a79e53e637071886cd1ceece4))

## [v3.7.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.7.0) (2026-10-29)

### Feat

- **protocol**: show the ASI camera in the device viewer for a run ([`ed509bc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ed509bc4b385c5a74a11f2a371737a3a60c78390))
- **protocol**: turn the device-view camera feed on for a run ([`5d08edc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5d08edc79897a676286b412f8e36a1d7322a39d8))

## [v3.6.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.6.0) (2026-10-15)

### Feat

- **capture**: units, grouped keys and field descriptions ([`ab108b4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ab108b4d4f80c5c9ad1dc8042967589be6124cb6))
- **capture**: pair each frame with its exposure settings ([`6a79c1f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6a79c1fa3a978b5b7e7c798ca92d8a701c8ad2af))
- **capture**: embed capture settings as PNG metadata ([`aef5a7d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/aef5a7d86b64f1974e8543a8fcff3f09a7ffccb3))

## [v3.5.2](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.5.2) (2026-10-07)

### Fix

- **capture**: write capture PNGs atomically, faster ([`33b7737`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/33b77378c7066660b60b473282327f16c1f6cadc))

## [v3.5.1](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.5.1) (2026-10-07)

### Fix

- **camera**: hand off ASI frames on the camera thread ([`6cc61b1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6cc61b18ba8135ff664b54c0d3c6ce1924b47ad7))

## [v3.5.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.5.0) (2026-10-07)

### Feat

- **controls-ui**: attach the capture chain to every selected step ([`51deae4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/51deae4f70a106c69d29b4489bce85100a41e481))

## [v3.4.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.4.0) (2026-10-07)

### Feat

- **ui**: save and pick Multi-Channel mix presets ([`0396674`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/03966747c8d5320e92ebcbedb983ec567d1af971))

## [v3.3.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.3.0) (2026-10-07)

### Feat

- **ui**: edit and run Multi-Channel chain rows ([`28dc153`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/28dc153daec8ba2bc706823870e1abe95856bace))
- **controller**: apply a Multi-Channel mix in protocol steps ([`5e00c7b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5e00c7b291bc657dd3d2f4170caad411c2ce0a4c))
- **chain**: let a capture-chain entry hold a Multi-Channel mix ([`0214c97`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0214c9723368103d32a6c6a0343854ec575cbc4b))

## [v3.2.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.2.0) (2026-10-07)

### Feat

- **ui**: collapsible Multi-Channel mix group ([`75108ec`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/75108eca4b7d62f1a5110bf79eb82fc2e6c9f714))
- **ui**: show the Multi-Channel mix sliders in the pane ([`c38f585`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c38f585cc6dc7bcc0127d7e3684885751dc5145d))
- **ui**: add a Multi-Channel LED mode to the controls pane ([`fde4e8d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fde4e8d7490e0bb87b80e28f1efaf215ec306512))
- **ui**: persist per-channel Multi-Channel proportions ([`bfdaddf`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/bfdaddf3029314572d6230b9062452ec2cc30db8))
- **controller**: add a validated set_led_intensities request ([`d060170`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d06017004654e25bc5c4d13933493d3fbb9cf8c7))

## [v3.1.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.1.0) (2026-10-05)

### Feat

- **capture-chain**: add a per-capture camera lead time ([`2982ad7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2982ad78b5ca715ab5f7bb76d2c7bc8e609fd7d1))

### Fix

- **controls-ui**: keep the sole capture phase clickable ([`9bdf0f2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/9bdf0f21e797ca35abf0816611725e7f190ed291))

## [v3.0.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v3.0.0) (2026-09-29)

### BREAKING CHANGE

- requires a Microdrop release that includes the
image_viewer plugin; the panes and their preferences now come from it. ([`d56e5a8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d56e5a8ba1c07083d40abf69649516e680c7e6c7))

### Feat

- contribute a Wavelength filter to the core image viewer ([`6f66e48`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6f66e48414a192ba61c677c658800e596e8a016a))

### Refactor

- **BREAKING**: move the image viewer out to core Microdrop ([`d56e5a8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d56e5a8ba1c07083d40abf69649516e680c7e6c7))

## [v2.5.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.5.0) (2026-08-11)

### Feat

- **examples**: plant clock jitter and dead spans in the demo log ([`7c3df6f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7c3df6fcc52186aa459db8863e7433006b627b85))
- **controls-ui**: window spinner and grouped heater controls ([`4c09ebc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4c09ebc18b42de075a7bc3bcff5fb362033909ab))
- **controls-ui**: averaging window for the heater time join ([`990b4a4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/990b4a4249f92fbfb6b10862328cb7654fbe62b4))
- **examples**: synthesize a heater log over a captures folder ([`30d77b3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/30d77b3424a7a292cfb96e93d4438514131aa845))
- **controls-ui**: temperature x-axis from the heater logs ([`36a4a3c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/36a4a3cdab77e485ec14e30fc7211cb19dd95edf))
- **controls-ui**: read heater logs, joined to captures on time ([`5212062`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/52120627a5030727d5426e5670f7f0e64d8e074d))
- **image-viewer**: accept the standalone app's capture stamps ([`80ebd4d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/80ebd4d177071defe8658f8296c361acf7e307d8))

## [v2.4.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.4.0) (2026-08-11)

### Feat

- **controls-ui**: add the Bridge gaps toggle to the plot pane ([`a8d9f39`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a8d9f3922a1f11e4b46261657f34356cd63ca705))
- **controls-ui**: bridge internal plot gaps by linear interpolation ([`39c798a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/39c798a431f601e7ab3d4a5085c2b003cd86f003))

## [v2.3.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.3.0) (2026-08-11)

### Feat

- **controls-ui**: bulk exclude/include images before or after ([`ac2034a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ac2034a79d84089653d120d5a0f0935763cea324))
- **controls-ui**: log the actual SAM session providers ([`a5fc2e4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a5fc2e421e783273cd7d812628ca5129b52b0dd2))
- **controls-ui**: add zoom in/out buttons beside fit ([`8ca2d46`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8ca2d467e9f78d683e9a487993f0aa081a9b6016))
- **controls-ui**: zoom sensitivity setting in the Advanced group ([`ed043df`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ed043df1ab61192989960f9f21b1ef04e88dc305))
- **controls-ui**: hovered-pixel readout as a bottom-right canvas HUD ([`9384317`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/9384317b498b308eda43df89a6f20b08bde30c38))
- **controls-ui**: scrollable advanced rows and analysis toolbar ([`4c71eda`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4c71eda12fa8a43f91d42ace0c7302814df0e80a))
- **controls-ui**: fast-tracking and GPU-encoder preferences ([`0b7fc6d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0b7fc6dabc734e6ff1ad4b2a799fb1c5feada168))
- **controls-ui**: Exclude-from-analysis checkbox under the seek slider ([`f9a9f97`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f9a9f97930b6baaab40f05f73af0c1465698b5b1))
- **controls-ui**: analysis consumers skip excluded images ([`b9c3fd6`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b9c3fd600c0b770b39c44d31fa7e334558163b2b))
- **controls-ui**: per-experiment excluded-images set on the session ([`5d2f872`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5d2f8726202154c0b53a88d594c83c0c1a223325))
- **controls-ui**: coupled max-size filter for AI candidates ([`49b6f2f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/49b6f2fb02b136d56352812392f3f0948508c408))
- **controls-ui**: collapsible measurement-settings row ([`10dd7c1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/10dd7c14e62d8b687394f878ad26c149ccab0e0f))
- **controls-ui**: collapsible clusters on the analysis toolbar ([`7eb7dee`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7eb7dee9c5f5bafdf36e321d9300fae1a3516eca))
- **controls-ui**: drift-check progress in the status readout ([`dde9b82`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dde9b82132e51c115977fbfdfac304677f61e305))
- **examples**: synthetic drift-demo series for the AI tracker ([`795ca8b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/795ca8bfcba814c6f4ed1d18cbf2816cb53f7b65))
- **controls-ui**: Help-menu AI support installer and optional extra ([`ba21ffb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ba21ffb31c6720a09b9f31a097d0214caf8ae977))
- **controls-ui**: AI toolbar glyphs and detection options row ([`4356427`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/435642786e3ea2c22913833372d11bebd78fd26d))
- **controls-ui**: candidate preview layer and AI-pick clicks on the canvas ([`2aedb11`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2aedb116fa093c55ff7712efc15e3aa68f32e94b))
- **controls-ui**: AI ROI controller with candidate accept flow ([`4d4c075`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4d4c07500e73ba584dcc4ce07e532f404f4a93ed))
- **controls-ui**: cancellable SAM weight download dialog ([`39781d1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/39781d1a013f403d153454825a2675476923acf4))
- **controls-ui**: AI model preference and analysis-model AI traits ([`8a6869d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8a6869da9d74043085961de3408c7b62f7904ccc))
- **analysis**: SAM job runner (pick/detect/track) off the GUI thread ([`988b02d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/988b02dd9e7de9e15ac85db00c075f713f03fb20))
- **analysis**: port osam session and SamRefiner ([`b7d2331`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b7d2331f2c248f853c6dbff3ef7d781e8a33ddcb))
- **analysis**: SAM mask -> Candidate conversion with vote dedup ([`742253f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/742253f8b8e27baac8ba3ca328c3a42ce5982110))
- **analysis**: SAM detection module skeleton with optional osam ([`a662964`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a6629649694475058f154496a65022d45cb96c71))

### Fix

- **controls-ui**: give the max-size filter its own 500 px default ([`4c33ce6`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4c33ce6bae1b5e2c60dda3ed2cfc39fd87ff1e3e))
- **controls-ui**: raise the candidate size-filter ceiling to 50000 px ([`18569cf`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/18569cf4d9fbfb0608426fe5f0f232b9a6c9b7c4))
- **controls-ui**: platform-restrict the DirectML installer step ([`5fcd6cd`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5fcd6cd11ef5988a17992c33d8ba037fcff7f46d))
- **controls-ui**: qualify the size spinners' dynamic bound names ([`55fa8e5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/55fa8e530dfd3e36fbb2b059575c9d6fc37c13c5))
- **controls-ui**: progress bar fills from drift-check counts ([`88f11cb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/88f11cb7713bee9c4a823b2a7c751b70628214cb))
- **controls-ui**: give the filename readout the top row's stretch ([`72be571`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/72be571d11057dea895f88f157242f7b549f0206))
- **controls-ui**: wand_shine/eye_tracking/ink_highlighter_move AI glyphs ([`8962bff`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8962bff88cf42c5c5355c3e372f79b6da46336cf))
- **controls-ui**: significance and size filters preview live on canvas ([`734b883`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/734b8833a2cc1b55c3a0f7e559676bd31b541ff7))
- **controls-ui**: final-review fixes for AI ROI identification ([`ee4ee45`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ee4ee452acaa6240c89c25e4b2dbed22b7a347a7))
- **controls-ui**: tree-kill installer cancel and keep step-1 success ([`f706320`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f7063201eb2b0cdcfeac0de58987122d38e887b3))
- **controls-ui**: candidate clicks win in every canvas mode ([`dd8f729`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dd8f729cf99f4ca9076dbbeb0dd8138a0f9e1786))
- **analysis**: keep track_running true when a newer track supersedes ([`4682f43`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4682f43479429d3ffe921dd77b43f52031cddff4))
- **analysis**: use double-underscore default for SamRefiner._session ([`cb34cdc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cb34cdc183576d4d5504049c70df98198ebf6394))

### Refactor

- **controls-ui**: group the bulk exclude/include rows, tidy spacing ([`8152bc9`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8152bc9f0d6e8bc229990a741628c9f50fe777da))
- **controls-ui**: pair the AI accept/clear buttons in one cell ([`19f225a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/19f225ae3539207b6c16ecbefd108f48632e93a7))
- **controls-ui**: tighten the pane-title separators ([`5c58bdb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5c58bdbabb34a05711b1b0f61ed2beef2ae90242))
- **controls-ui**: drop scrollable from sidebar and advanced groups ([`39ae1a6`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/39ae1a6ecab286d106135f5be195bbada5bc61cb))
- **controls-ui**: show the image summary in the pane title ([`bacf121`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/bacf121015bbd006b22ee1847a287227ce9ea7ef))
- **controls-ui**: toolbar back to a plain column ([`c5316be`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c5316bec78f721dad38320eeb5cc07442cedeb96))
- **controls-ui**: ball reference to the toolbar, scale readout atop advanced ([`1c2e0ef`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1c2e0efe2fd4f9af9506306bd85a8253b09f1baa))
- **controls-ui**: advanced settings as titled grids ([`dc0f19d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dc0f19d42ca7915e54d87495354ec60e4d490ed6))
- **controls-ui**: pixel and scale readouts join the Advanced row ([`76a914b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/76a914be611e0f547262cc42201fcb0c0d1a1ded))
- **controls-ui**: drop the fast-model drift-tracking option ([`44d72d0`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/44d72d0b03663ddddffce1293bd1c98fc6fb8d60))
- **controls-ui**: one Advanced dropdown over the bottom settings ([`b5394bb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b5394bbfda8ff591bcc348fdc02816ed92f99f5c))
- **controls-ui**: navigation beside folder buttons, reset up top ([`ee8ff79`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ee8ff79b477ae32e931e2a0e234a7fccae7783df))
- **controls-ui**: cluster the analysis toolbar with fixed gaps ([`14677b8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/14677b89e7e80ac2bf35ea3c2dbc9695bce7ae35))
- **controls-ui**: workhorse cluster right of the folder buttons ([`c82ae38`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c82ae38d7f08c2f7ab54a925b8d58ada3b64cc16))
- **controls-ui**: plot/export/clear-all buttons to the top-left ([`e731464`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e7314645f429b51decdcb42e9452514e2b981487))

### Perf

- **controls-ui**: async latest-wins image loading with an LRU cache ([`bf8c055`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/bf8c05545cef0d4837f2deb8317b032fdcbaf957))

## [v2.2.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.2.0) (2026-08-07)

### Feat

- **analysis**: collapsible sections in the controls mockups ([`4f6b9e8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4f6b9e8fb0d1d009cbc4a9568ba9313c852b2a10))
- **analysis**: standalone mockups for the plot controls ([`8078392`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8078392533df4c6f72e498b4059f96740b8cbd3b))
- **analysis**: add an outlier demo, and fix the stale plot ([`7994b46`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7994b46cfb110a6dd7a59ee3c1739b0a73993b32))
- **analysis**: drop outliers and smooth the drawn curves ([`2129602`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/21296021909619f0f5d2afd64ed1fdc5cc52493a))
- **analysis**: draw the rolling ball on the image as a guide ([`c7996d1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c7996d118100063df41827b538c4293efbaef54b))
- **analysis**: record fit quality and range with the parameters ([`2f35ee4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2f35ee4987aa73c8ccc83076eaa9611679cde73b))
- **analysis**: write the fitted parameters beside each export ([`cf74a18`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cf74a186ee6c35ee3ed4ddc7caa1dbe0e509c610))
- **analysis**: move the correction settings onto the image ([`7b33b0f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7b33b0f141f9a4d4a93e52e50ca1e5137252557e))
- **analysis**: rolling-ball background correction ([`639c2b1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/639c2b1770cbf3787c81f49e14f0533a2f3aa144))
- **analysis**: correct against ROIs marked as standards ([`2a776aa`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2a776aaaac18f0f2fccbdcb644a59f5a7b0f41f7))
- **analysis**: theme the chart, and let the pane's sections resize ([`dd9be3a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dd9be3a9e59007a929620c1f86a5d7887a2da804))
- **fluorescence**: follow the app's light/dark theme ([`094fc6c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/094fc6c0c92d2e9362088811e8ad1aa4082a9911))
- **analysis**: set a starting value per fit parameter ([`ee60652`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ee606526e958e7790a731c43dc4f1867e43ac6a1))
- **analysis**: edit the fit equation from the table ([`2917ff2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2917ff298a88dd6d07aa4a69094861f5199c2e39))
- **analysis**: fit any equation the user types ([`f4948b0`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f4948b082e90509e154cbd80724fe8f2fb17af0d))
- **analysis**: light up the armed tool, delete on Del ([`52ef71a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/52ef71a7d714120fb0c2bd1226b51b5c5b3f6964))
- **analysis**: keep draw tools armed, and copy/paste ROIs ([`e0ff1e2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e0ff1e286968cc0b917c7bd2d96b2ea6d0ed4340))
- **analysis**: round a box's corners from a grip ([`fe67a88`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fe67a88e18ba3be609256b75cf2556937b9ddea8))
- **analysis**: add the subtract-first transform ([`fa542b8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fa542b83a2aad22b64d7717549c53b17017337e4))
- **analysis**: draw the background ring on the canvas ([`497b15d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/497b15d82f9ece138999639e306e344c9eb55e30))
- **analysis**: put the ring parameters in the cache key ([`c8b7575`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c8b75751d62056c54d3aaaaf68f52b8c16862747))
- **analysis**: zoom, pan and scroll the plot pane ([`bc6c987`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/bc6c98762f31014bf6575fd65b9aba2d788c8f8a))
- **analysis**: say when the worker pool is starting ([`f6cc45d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f6cc45ddc199ab45c28bff691000ea82af11b32d))
- **analysis**: count the batch progress image by image ([`f3a5cf8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f3a5cf89fd3b203bb5c66c9587fd2591c37785b0))
- **analysis**: export the normalised series beside the raw ([`53015bf`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/53015bfbbbb4601c830f3642678eb65ae7f07370))
- **analysis**: apply log scales and count hidden points ([`90cfd15`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/90cfd15f9a7db9ff89d737529d294fbed3d0b6b6))
- **analysis**: add log and normalise plot toggles ([`ae66a86`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ae66a868de111b60567978d80f044da5418c5afa))
- **analysis**: normalise each ROI series to its own range ([`414a1c2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/414a1c2f29551e56d68099841f32dd5aed401709))
- **analysis**: report ROI area in the table and the CSV ([`0781386`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/078138643a217e7d6261b06600bd406ccd8a425f))
- **analysis**: label the per-area axis with its unit ([`d50e7f7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d50e7f764e8265606fc81fddac3b6ae5d7eb5204))
- **analysis**: derive integrated and per-area statistics ([`77b46db`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/77b46dbd843585197074628e5f671c5b93f66a9d))
- **analysis**: add pixel area and its unit label ([`a2c2082`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a2c2082b7afb20cfe199acb891436c2a023dbfb0))
- **viewer**: add the scale controls and readout ([`29aa728`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/29aa728fbeb09ee9166b2604ee1d924229315115))
- **viewer**: draw the map-style scale bar on the image ([`57e98ef`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/57e98efb1d5909fb65e691d17634f6134edd5166))
- **viewer**: rubber-band a scale calibration line ([`05d4308`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/05d43082f3e859b9de1f0333d48229b81d408dbc))
- **viewer**: persist a per-experiment scale calibration ([`43f4fd1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/43f4fd1897666e2128bd681d4f6fbe064d11aa4c))
- **viewer**: add the scale-bar units and snapping maths ([`6bad553`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6bad5535efa4b10924fb432190763f9b2aa92520))
- **analysis**: swap the plot checkboxes for in-place toggles ([`eb4db4e`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/eb4db4e79f3ef50b1dba2b73a5de916b1fb0ee70))
- **analysis**: add eye and alpha editors to the ROI table ([`a9c6101`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a9c6101ad470bed43a9b00b5e4694441ff91615a))
- **analysis**: give each ROI a plot visibility and alpha ([`50fda0f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/50fda0f5119ce828472280c162f4e6399678318b))
- **analysis**: draw contour ROIs by placing nodes ([`acf9cb6`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/acf9cb683f5b172eb54488c4bc08db39b46ce74f))
- **analysis**: add the contour ROI item with node grips ([`0cbca80`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0cbca804c6980d496181387d2854651b29ee3754))
- **analysis**: add the polygon ROI kind and its tool mode ([`7484e4b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7484e4b6c96b4c3c00e3d391a10206d9c41c392d))
- **analysis**: mask contour ROIs from a vertex list ([`cad064b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cad064b2187ab76888858db81d8be108385a745b))
- **analysis**: draw capsule ROIs from the toolbar ([`cef8ce3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cef8ce3e2650c9a982d352f51bd9ebc99be1f7c6))
- **analysis**: add a rotation grip and ellipse resizing ([`5d4e092`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5d4e092fba202ff0967f965e9ebd84d9dfac408e))
- **analysis**: migrate ROI kinds to ellipse/box/capsule ([`2eda981`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2eda9813a6c2694129d41a0239c78096ca8340f6))
- **analysis**: mask rotated ellipses, boxes and capsules ([`6811a6e`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6811a6ead72c891de349e17f8eb6a451ae3f788b))
- **analysis**: add canonical ROI geometry with an angle ([`6d94174`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6d94174752fb73597048abd6968c4898d2208418))
- **analysis**: add the "Trim poor tail" plot control ([`0fa6e53`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0fa6e532592d5fc5c783ed8fc0e8e64a1406b75d))
- **analysis**: trim poor fits to the leading points ([`7c9a258`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7c9a25806f551ecb5f002786ddf329df652e8ad5))
- **examples**: sigmoid demo disk with fastest-change ground truth ([`0196764`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/019676465497d5a59b996ae9616fe18aff1d5d29))
- **analysis**: plot view modes (d2 curves, fastest-change bars) ([`0b265c3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0b265c39839ea85e530aa1e6701f001c20bf91bb))
- **analysis**: persist plot view_mode figure setting ([`7f40fe4`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7f40fe4d53311ca0d2e08509a74da9fe1261d53f))
- **analysis**: sigmoid fit, first derivative, fastest-change time ([`c761fc2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c761fc22df34c0aafad2433c6f6b011fe8705850))
- **examples**: fit-demo experiment generator with ground truth ([`2389cba`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2389cbac0e9f03eed2deea087f1d84f8ee0ae19d))
- **analysis**: fit controls, legend toggle and equations popup ([`77cf58b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/77cf58b9c3d82cbb4941c1914f691c9f83967dba))
- **analysis**: draw fits, equations and derivative markers ([`a86ac98`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a86ac98556e5c03a2e658797fcd49ff520f8b946))
- **analysis**: persist fit, legend and derivative-marker settings ([`f0d3583`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f0d3583e0a3b2cbfa3192ca4e6d70ef7ee73b10f))
- **analysis**: curve-fitting core with second-derivative extrema ([`672d071`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/672d071e8fbd775643199c69278eb9fb6bc2610a))
- **viewer**: sidebar layout with vertical analysis toolbar ([`643e744`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/643e7440eb86b9230f6b831301b7d383ec91bab2))
- **analysis**: axis limit controls and publication export ([`cc8a581`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cc8a5817b0f273dfb5d1d47843bd63845b38f0be))
- **analysis**: ROI table with rename, styles, live stats ([`44a2a36`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/44a2a36234a6edb72fb5e99ee182ae8d7fe7a053))
- **analysis**: plot stat selector and per-ROI line styling ([`32c05aa`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/32c05aab56d0dbcdf3dbe51e4934239069e7ada5))
- **analysis**: persist stats per experiment, warm pool at startup ([`69b7fc5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/69b7fc5d1a2e2e8135f68a6b7fc78e6dc8468dc7))
- **analysis**: session + stats-store persistence (v2 config) ([`914140d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/914140d7f06be1f6642d0efa282aef4631ac966f))
- **analysis**: add AnalysisSession, RoiStyle, FigureSettings traits ([`1fb6fc2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1fb6fc282a6a483829e9bc6a3be184471d6b9d3e))
- **image-viewer**: add ROI intensity plot dock pane ([`13aa676`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/13aa676ada9cd0b3d765ad7137621df34541e62d))
- **image-viewer**: add ROI analysis toolbutton row ([`a4226d8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a4226d85aaf3a607dc15874696fa3338edfe8c16))
- **image-viewer**: orchestrate ROI batch analysis ([`7c0758f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7c0758f78c5a40432402e38d290c86629727b88f))
- **image-viewer**: draw/edit ROI layer on the canvas ([`331cfcd`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/331cfcd5a820bff5e5fb43e63205a40db027ba84))
- **image-viewer**: persist ROI config and intensity CSV ([`f21eb50`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f21eb50f8bf9455a470ba9b7c8ee10d0fa6c1888))
- **image-viewer**: add ROI batch compute runner ([`91e5785`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/91e57859dcb2aa4d838ca62a7c3b186e1ec8b73d))
- **image-viewer**: add pure ROI stats compute layer ([`24295f6`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/24295f63abc63773aaedb8e2faf3433bfa764b81))
- **image-viewer**: add ROI analysis model layer ([`7cd58ea`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7cd58ea58d44efa2b28310e2a8361ca99b8db549))
- **image-viewer**: add All choice to image-group filter ([`290f670`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/290f6706d1cba2ca2a269e753f6df1f55e9e9f05))
- **image-viewer**: parse capture time from filenames ([`da9c5a7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/da9c5a72ed8fe08d106f60202514e219301041e6))

### Fix

- **analysis**: enable the ball controls the moment they are toggled ([`21f34af`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/21f34af9dea0c2a47d653816a870b8d368f4d1f3))
- **fluorescence**: keep the icon font under the themed stylesheet ([`52a00de`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/52a00de6ff641e200c6fe0b4f8541bb651a4b0ed))
- **analysis**: show the fit on opening, and repaint on refit ([`7926d21`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7926d21e876f6b329901e6816a293970460cff9b))
- **analysis**: report the sigmoid's own 4PL parameters ([`3796e60`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3796e60a61c68f1387f700bbee7c299c5d662317))
- **analysis**: stack the background ring above the image ([`fb1eb3d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fb1eb3da72e777ae6d895bed0c995a2bcc21df72))
- **analysis**: drop pre-ring stats entries at load ([`c717e23`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c717e235e5c2f82a1a8730b8806590815b50238d))
- **analysis**: measure background in a true annulus ([`743c6c0`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/743c6c0bc36b84f49595b1bc06bc93b65444b32c))
- **analysis**: advance the batch progress and show it once ([`6fea5af`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6fea5af709377ec94a82d609921fcb5a08720561))
- **analysis**: format the area cell in significant figures ([`f25565c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f25565ccf8ec0e89ade98f96beb815528b4efa5d))
- **analysis**: remove bar container, not bars, on plot refresh ([`8ce472f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8ce472ff078a80b20af6124c55fad8671a79b002))
- **analysis**: proportional equation-table columns, compact R2 ([`d229d02`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d229d02435c21d71754b3cf256d3e2ab4eeffb77))
- **analysis**: make plot margins WYSIWYG and pane split draggable ([`40de9da`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/40de9da0aa03b862c73d6ec6eadf2b280c10fe3b))
- **analysis**: guard pane teardown for never-created panes ([`b021272`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b021272f8f04acd8032dea743c16dedee3841f3b))
- **analysis**: address final-review findings ([`b3e2f88`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b3e2f88477cd88a03815751abb2479ff0907b94d))
- **analysis**: defer capture_service import in ROI export ([`7ef1d90`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7ef1d90b170140dae0e9e636b2d0b4c57b11841b))
- **analysis**: guard handle drags in sync, heal broken pool ([`694536b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/694536bcbfe859c41adc8d912f9508a01b40cc92))
- **analysis**: address final-review findings ([`7da98f8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7da98f87a969f80c3ff1cd0e686c84117476ad4a))
- **image-viewer**: make instant ROI stats robust to batch restarts ([`550d37d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/550d37d87dfc7e9b35826250961e39a716836577))
- **controller**: adopt the monitor's claimed serial handle ([`6eaf32d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/6eaf32dcb23b5186b429b3271d022c73137e2ea9))
- **controller**: relinquish port on wrong-board whoami identity ([`5c8feca`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5c8fecaa29e3a3068c2c721fad54f3e61ef410b4))

### Refactor

- **analysis**: compact toggles and Bkg Ref labelling ([`79ddadc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/79ddadcd27ea77ef33dcc94c7245fc195c41fe12))
- **analysis**: rebuild the plot controls as the reviewed tabs ([`3573eb3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3573eb3900a395dde00ceb9763e725f1eed75dcd))
- **analysis**: align the Axes table with a real Qt grid ([`fb7dabe`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fb7dabe9ab3d946a2624a552d6f90a33e089bc4b))
- **analysis**: settle the controls mockup on the tabbed layout ([`52909e2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/52909e20824bc31b532133fcbf58733da17c889a))
- **analysis**: restructure the controls mockups per review ([`b88819c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b88819c6de6cb315d7a24fd175d9fc2c6ab0a0be))
- **analysis**: name the bare numbers ([`30e4544`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/30e4544c2818066e67432c4715d17e5f2dcb73cd))
- **analysis**: rename standards to background references ([`effab09`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/effab098d03455475ff845a40b9912edc84d0a14))
- **analysis**: group the stats store by image, one per line ([`dbc531a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dbc531a6d799764509598c9c81aed8a2fda3d57b))
- **analysis**: export intensities long rather than wide ([`5619ba1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5619ba198f67f679482f880823f6ff6f529b0d0b))
- **analysis**: draw the ROI eye as a cell, not a button ([`5816bdc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5816bdccbd15867280a458f74f1d52a6a60e1179))
- **analysis**: always show the scale bar ([`a3f22e5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a3f22e5c7ddeafda5abc333689be590ca1002e64))
- **analysis**: split ROI handles and canvas layer out ([`0b5cdab`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0b5cdabf6c8ebb47f4d4950623cd5b91248053ce))
- **analysis**: TraitsUI plot controls, scrollable pane ([`3bb87aa`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3bb87aaeb27a45d00aa64e26ec4594e44cc4943f))
- **analysis**: plot pane derives its own series from the session ([`64bab6e`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/64bab6ef6339e8645fc971d783d30e0f00ee63ba))
- **analysis**: move per-experiment state into AnalysisSession ([`a585db9`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a585db92a4b855fd8553519225c6dd9324428d24))

### Perf

- **analysis**: run the ROI batch on threads, and show the ring as a band ([`e4b9283`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e4b9283fd77353b93eb6dc58a0d609ab3581e33f))

## [v2.1.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.1.0) (2026-07-23)

### Fix

- **firmware-upload**: drop hardcoded dev firmware path ([`d49787d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d49787d67c6dfdbcac3bbe226f5b8a5ab957a0c2))

## [v2.0.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v2.0.0) (2026-07-22)

### Feat

- **controls-ui**: lower the camera exposure minimum to 0.032 ms ([`f762077`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f762077a93a8671d119fa673250955ed43e7d59d))
- **fluorescence**: live run mirror, per-run camera, phase folders ([`26d1a67`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/26d1a6753853f4528933576158dc7afc0550a61d))
- **image-viewer**: experiment-wide browsing and navigation ([`fa8e9f1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/fa8e9f18a61adba328d441dbf28685c0da91dfb2))
- **controls-ui**: show a '-' placeholder for the board device id ([`3966041`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3966041e5edf8f93c8c5c3a51f11f108a91c9e8a))
- **controls-ui**: blank device id until the board's whoami arrives ([`d9407f5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d9407f5b2a1b6935579835e335d2361c5749fe42))
- **controls-ui**: keep the port combo in sync with the detected port ([`8e0645a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8e0645aeb177ff88d651ecb7e5c8adc4a01bf1c2))
- **controls-ui**: zip source, board device id, timeout spinner ([`69dfe30`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/69dfe3071e3ec978207031aeaefa91248f96a7f1))
- **uploader**: accept a .zip firmware bundle ([`1b837a1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1b837a161b451628cbf84964b584329bf5732546))
- **deps**: declare mpremote as a conda run dependency ([`7135fd2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7135fd25a71a6fb1ef027d98f9fc967ced6d0898))
- **controls-ui**: Upload Firmware entry in the Fluorescence menu ([`70d0cf0`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/70d0cf030c7f655659f8dfac7260ee4779e54bea))
- **controls-ui**: firmware-upload dialog MVC subpackage ([`c645d46`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c645d4687b6974f75b1cc29c6d070bd7860e4189))
- **controls-ui**: ferry firmware-upload signals into live_state ([`f86c2db`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f86c2db08786cf34dc98f37315df1d4fbb183151))
- **examples**: firmware-upload dialog demo ([`5d3cf2b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5d3cf2b1d5333066267a1338bb55d7c64c628919))
- **services**: firmware upload service implementation ([`7cd56e7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7cd56e74bd70e2d3905ba147c3535504e98d7f84))
- **fluorescence_controller**: Add firmware upload service ([`1889be8`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1889be87e3a73d0642ceaf82d0a7434ad0e5500d))
- **uploader**: port mpremote firmware uploader from standalone script ([`ffc4295`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/ffc4295b586d90bd3d53cc7e033a4cbb24770ea2))
- **datamodels**: UploadFirmwareData payload and validated publisher ([`bb92f5c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/bb92f5ca3714aa15b5da0b608f41e1e7573c2dac))
- **consts**: add firmware-upload topics and Pico board ids ([`b53e54a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/b53e54afc80ca1a61a0e0ecdbc85917684d64236))
- **chain-column**: fire entries at step start, end, or both ([`dca8bc7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/dca8bc787485ea4acd868fdb498b5f8f14a88258))
- **controls-ui**: Start/End capture-time toggles in params pane ([`e6c880a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e6c880a22279995cb62d5a8e0c70e2848be9ca50))
- **controls-ui**: carry capture phase fields through panel/row ([`d981270`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d9812708d086a78e0e45939eed751ee95fc7d42a))
- **capture-chain**: per-entry capture_start/capture_end phases ([`f180ac5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f180ac5c4ac35d3f63f0f422138f5e876685698c))
- **controls-ui**: collapsible viewer sections + folder in pane title ([`69bf72f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/69bf72fc5b63972e8ce4eaa22932bb2e855aca89))
- **controls-ui**: burst-aware image viewer with wavelength filter ([`e7d7e3d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e7d7e3d1503187e1e2257b2aa0fbbfa8c5dd838f))
- **controls-ui**: derive chain labels from tag_wavelength_index ([`18996a0`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/18996a0c77ec1ce339f00ff0858905fd554c6a49))
- **controls-ui**: route-table chain view, glyph buttons, row deletion ([`28022d2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/28022d25c4c99a9f5513748e475166a0223987be))

### Fix

- **uploader**: wipe filesystem per entry, never rmdir the root ([`e7f4271`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e7f427150b5788bb156a41e74e0d4d40ccded859))
- **chain-column**: end-phase burst folder gets _end suffix ([`2b04f09`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2b04f09b863a4293134ed06733332fbd3069a4e6))
- **fluorescence_controls_ui**: Adjust controls view glyphs + layout ([`62b9255`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/62b925594df253125cf89fb641932bacee4459fe))
- **controls-ui**: re-highlight the moved row after up/down ([`5316ddc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5316ddccf48f329f47def3bdb9982efa5d03df3b))
- **controls-ui**: stale-echo guard, up/down repositioning, one-shot capture ([`d91afbb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d91afbb4c3eccc6d4d73a870831206a832e7eb2b))
- **controls-ui**: seek sliders count 1-based in the view ([`aa6549f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/aa6549f20570d780352911cbd1858ed6589267e5))
- **controls-ui**: name pane bursts by dotted path, stamp filenames ([`1c20ff5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1c20ff5108817fa31c96856ccefe4d38299e8d43))
- **controls-ui**: persist run toggles, guard attach dialog mid-run ([`c3578cc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c3578ccbc522754e44f656eae7e79f0499b5f230))

### Refactor

- **firmware-upload**: rewire onto the shared peripheral base ([`0177b05`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0177b0560c66ed6b282bdd41218f7bec3b94eac5))
- **services**: route upload status lines through the logger bridge ([`80ba7fd`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/80ba7fdac2d154ee6f1ab18956c9c23c9cb300de))
- **examples**: demo reuses the plugin's firmware-upload dialog ([`f6d5f47`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f6d5f47af17bbd7f8589ebaeb270c53b388241ee))

## [v1.0.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v1.0.0) (2026-07-17)

### BREAKING CHANGE

- the `mode` trait and the `br_*`/`fl_*` scalar traits
(br_wavelength, br_intensity, br_frequency, br_exposure, br_gain,
fl_wavelength, fl_intensity, fl_frequency, fl_exposure, fl_gain) are
removed from the pane model and FluorescencePreferences. The old
`fluorescence` compound protocol column (fluorescence_on /
fluorescence_settings cell ids) is retired; existing protocols' old
per-step fluorescence settings are dropped on load and are not
migrated — rebuild affected steps' chains against the new
`fluorescence_chain` column. ([`cf18825`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cf1882533438d36f87d2b26e60e5f83bf99b4018))
- the mode selector and per-mode brightfield/
fluorescence control groups are removed from the fluorescence
controls pane view. ([`1625718`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/16257180bfffc33750ff0a6a6f7df3d6a97bb24c))
- PERSISTED_CONTROL_TRAITS drops mode and every
br_*/fl_* trait in favor of the single-name set (wavelength, intensity,
frequency, gain, exposure, device_viewer_stream, auto_exposure,
auto_gain). FluorescencePreferences and FluorescenceStatusModel lose
their mode/br_*/fl_* traits accordingly; controller.py and view.py
still reference the old names and will be updated in a follow-up task. ([`873e860`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/873e860d1494174b6053ebe61721d03edb847db6))
- the fluorescence compound column
(fluorescence_on/fluorescence_settings) and FluorescenceStepSettings
are removed. Existing protocol files with per-step fluorescence
snapshots must be rebuilt as capture chains; there is no migration. ([`0afd507`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0afd507d260f24fd9890fbc76f71d9ba5cd504f2))

### Feat

- **BREAKING**: release capture-chain rework as 1.0.0 ([`cf18825`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cf1882533438d36f87d2b26e60e5f83bf99b4018))
- **controls-ui**: recursive raw-capture discovery for burst folders ([`c6da079`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c6da079b772e0bb6785cf67e8bc1b01065ac70af))
- **protocol**: per-entry burst execution with withheld-ack failures ([`101d040`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/101d0402bf78c46540145389fe9ffadc24be82b4))
- **controls-ui**: burst capture service + active-feed registry ([`2a713e7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2a713e74f0967d9ccf8133d7a4ae8b0072519df1))
- **BREAKING**: **controls-ui**: single param panel + chain table view ([`1625718`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/16257180bfffc33750ff0a6a6f7df3d6a97bb24c))
- **controls-ui**: live single-set LED rules + chain attach flow ([`54f614d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/54f614dc58e94bcf7f8f074120c7213ef13b1fca))
- **BREAKING**: **controls-ui**: single param set + chain rows on the model ([`873e860`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/873e860d1494174b6053ebe61721d03edb847db6))
- **BREAKING**: **protocol**: fluorescence_chain column replaces br/fl compound ([`0afd507`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0afd507d260f24fd9890fbc76f71d9ba5cd504f2))
- **protocol**: capture-chain value contract ([`2bb1df2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/2bb1df27191064fa45af97e7915950755c4fd2c8))

### Fix

- **protocol**: read preview flag from ctx.protocol in on_pre_step ([`e0fd377`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e0fd3776e287d6ebb08f30e37f456baad19076e6))
- **controls-ui**: keep chain selection on own-edit row_selected echo ([`7589fdc`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7589fdc4ae42d0cee66185c75a3bc5ca37da0fdb))

## [v0.4.1](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v0.4.1) (2026-07-15)

## [v0.4.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v0.4.0) (2026-07-14)

### Feat

- **controls-ui**: stream master gate for the LED board ([`3da5485`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3da54855b3fe865a050ea2359156abb2ee694f78))
- **controls-ui**: own Fluorescence Settings preferences tab ([`9221af7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/9221af7d62f43f8846fe8988bc27901a00450a52))

## [v0.3.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v0.3.0) (2026-07-14)

### Feat

- pane and protocol steps live-sync, apply checkbox on column ([`25dedbe`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/25dedbe76425c17d88396665f2f8a68a8f43bccb))
- **controller**: protocol LED apply with settle-then-ack ([`eeee6a5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/eeee6a53ca233ad5bdbb32efcf02df73d767f2fc))
- **cameras**: default to auto exposure/gain and full USB bandwidth ([`758bea3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/758bea312a712fe82486aca6d4f73540839160b1))
- **cameras**: adopt auto exposure/gain values on auto toggle-off ([`d67742c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d67742c281adbcfe21f28d455f90df08d70c4551))
- **image-viewer**: refresh on capture events ([`35903a5`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/35903a5126055b070841e199ae95a71377b53a26))
- **controls**: auto exposure / auto gain checkboxes ([`8be2ac9`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8be2ac9428ce004c7efa2f7c1bddb0e7d4b0418e))
- **advanced-camera**: tabbed Advanced Fluorescence Camera Controls pane ([`5869ae3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5869ae38918d7a51b4283899e56493ff83bf1922))
- **cameras**: shared advanced settings + feed forwarding ([`7c567d3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/7c567d36203ae7266993b86c11956856082737c7))
- **cameras**: advanced queue, software auto-exposure, temperature poll ([`d594a08`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d594a08bcafa370d0447fd21c3d71d21c4792172))
- **cameras**: advanced SDK API in the zwoasi wrapper ([`d7dd9d1`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d7dd9d127c3aeb4661bb81df3ac3a4f0985a3a6e))
- **controls**: Device View Stream checkbox for the ASI preview ([`f3047bf`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f3047bf99ef524a1f9c1a24f08fd0c3bf7487e01))
- **controls**: slider editors and float exposure for pane controls ([`0ab7a98`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/0ab7a9828ec1c48e39000d98f3afe727ad8a9c8c))
- **protocol-controls**: register plugin in wheel + fluorescence_ui group ([`d67c165`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d67c1656503582e6af3b29a43b5fbdca29a365f8))
- **protocol-controls**: per-step fluorescence settings column ([`d0d316f`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/d0d316f2c027af4794188351cc491ed07e3af585))
- **viewer**: 16-bit image viewer dock pane ([`a702061`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/a7020618be8bea967f581265e745aeef8869c41b))
- **controls**: per-mode camera settings persisted via preferences ([`19fc3d9`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/19fc3d937a466364a60be4fa78aa1b3cae581518))
- ZWO ASI camera support with bundled SDK ([`aaeb0ae`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/aaeb0ae49e5c5eb1d75d868783d4dc0b2e7cdc92))
- live camera preview dock pane ([`141271b`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/141271b53e6041b14deb98f565df594befb0399f))
- driver-notice preference + Help-menu driver link ([`21561d2`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/21561d232dc23afb3c12529b04335723514d9cbf))
- ASI driver download notice on Windows ([`5000a5d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5000a5d2301279e23bbbb80b0854cf590796f0db))

### Fix

- **controller**: serialize and harden board serial writes ([`8614313`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/86143134679fd9e1b938f4bd94fd6749dcb9691a))
- **protocol-columns**: LED settle via ctx.sleep for honest timing ([`628117e`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/628117e696fe9461188f619548255b5cb9a040db))
- **controls**: handle the backend's searching signal ([`9b4a227`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/9b4a227f5cacb59c73d3f31bc2e6e103f924055f))
- **controls**: restore status-bar icon lost to pane-id convention ([`43d04dd`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/43d04dda898d48132ea02cd2194f3bc11a103e2b))
- **controller**: raise LED PWM frequency minimum to 20 Hz ([`cb6980d`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/cb6980d4611ee663d42a7e03e97ca004d53dfbba))
- **controls**: persist intensity values across sessions ([`f0b890a`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/f0b890abacc4864f45adcdd2059aaa2c0c6b4921))
- **camera**: stop ASI feed cleanly and show true colors ([`8f332ac`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/8f332ac8eac9539b2a61b00d07b9c278598d6343))

### Refactor

- embed ASI cameras in the device viewer ([`5b80807`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/5b80807ab9793b228d27e625bb74e90d853ac4d2))

### Perf

- **cameras**: downscale + rate-cap the device-viewer preview ([`e2d6cea`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e2d6ceae016ec962194f3551f9d923ffc01e9250))
- **provider**: emit display frames only when a preview is connected ([`929d1a7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/929d1a7c016f9c6d979d56bbcd1992d820a6a43f))

## [v0.2.1](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v0.2.1) (2026-07-08)

### Fix

- identify the board via whoami, not led_help ([`1124d1c`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/1124d1c6ccf40806a2e713223ab53523537d1026))

## [v0.2.0](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/releases/tag/v0.2.0) (2026-07-08)

### Feat

- board identity probe + collapsible sections ([`437d628`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/437d628d4dcc6c02198c00dd3fe3ca9db95f398b))
- intensity controls as stepped spinboxes ([`084d943`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/084d943ac691467e1f0d36f28b426d4bded5a4b5))
- clickable status icon with fluorescence tooltip ([`de24aeb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/de24aebc68fd0475c33b954d8b7647fb68235be2))
- per-mode LED controls dock pane ([`3559da9`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/3559da9b3fc835e7e7725cc0bf7fe6d0174416ea))
- typed LED command handlers ([`4ac6564`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/4ac6564bb8c6389017000b2efd2d8475822e097e))
- fluorescence status/controls UI package ([`275bedb`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/275bedb7481ef0a512eabda8e64d8734cba6334e))
- fluorescence backend package ([`e249ad3`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e249ad302d0c33b722bcaa356dd8d29191ce399d))

### Fix

- status icon green on connect ([`e47a791`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/e47a791d69d413792c1ecf7e5ee109c43ac3e771))

### Refactor

- light toggle as in-place button ([`c34fcb7`](https://github.com/Blue-Ocean-Technologies-Inc/fluorescence-microdrop-plugin-py/commit/c34fcb73061c2a11093d32ce065c31893f755de0))
