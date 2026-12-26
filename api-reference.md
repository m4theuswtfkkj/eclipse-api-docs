# Eclipse API 3 reference

This reference applies to Lua, Python and JavaScript mods. For installation, data types, events and example mods, see the [developer guide](README.md) and [worked examples](examples.md).

## Reading the reference

- Signatures use language-neutral positional parameters. A question mark after a parameter means it is optional; omit it to use the default.
- `none` means the method does not provide a useful return value. Arrays begin at index 1 in Lua and index 0 in JavaScript/Python; plain objects are dictionaries in Python.
- Methods can be available yet return a fallback when the game or required feature is unavailable. Gameplay mutations are local-world features. Check the active world and session first.
- A compatibility no-op is callable but performs no operation. Compatibility placeholders may also return fixed values. Recorded metadata is not necessarily live game state. Boolean success can mean a request was accepted rather than that a native operation completed.
- This reference describes the public API only. The launcher's own implementation is not required to write a mod.

## Namespace index

[Block](#block), [Eclipse](#eclipse), [Eclipse.anim](#eclipseanim), [Eclipse.api](#eclipseapi), [Eclipse.audio](#eclipseaudio), [Eclipse.bus](#eclipsebus), [Eclipse.camera](#eclipsecamera), [Eclipse.chat](#eclipsechat), [Eclipse.cinema](#eclipsecinema), [Eclipse.color](#eclipsecolor), [Eclipse.commands](#eclipsecommands), [Eclipse.crosshair](#eclipsecrosshair), [Eclipse.customEntity](#eclipsecustomentity), [Eclipse.debug](#eclipsedebug), [Eclipse.device](#eclipsedevice), [Eclipse.entity](#eclipseentity), [Eclipse.events](#eclipseevents), [Eclipse.game](#eclipsegame), [Eclipse.hand](#eclipsehand), [Eclipse.http](#eclipsehttp), [Eclipse.hud](#eclipsehud), [Eclipse.info](#eclipseinfo), [Eclipse.inventory](#eclipseinventory), [Eclipse.math](#eclipsemath), [Eclipse.mobs](#eclipsemobs), [Eclipse.model](#eclipsemodel), [Eclipse.net](#eclipsenet), [Eclipse.options](#eclipseoptions), [Eclipse.packets](#eclipsepackets), [Eclipse.particles](#eclipseparticles), [Eclipse.player](#eclipseplayer), [Eclipse.raycast](#eclipseraycast), [Eclipse.registry](#eclipseregistry), [Eclipse.render](#eclipserender), [Eclipse.render3d](#eclipserender3d), [Eclipse.screen](#eclipsescreen), [Eclipse.settings](#eclipsesettings), [Eclipse.shader](#eclipseshader), [Eclipse.sky](#eclipsesky), [Eclipse.storage](#eclipsestorage), [Eclipse.texture](#eclipsetexture), [Eclipse.time](#eclipsetime), [Eclipse.timer](#eclipsetimer), [Eclipse.touch](#eclipsetouch), [Eclipse.touchCircle](#eclipsetouchcircle), [Eclipse.ui](#eclipseui), [Eclipse.uiAnim](#eclipseuianim), [Eclipse.vec3](#eclipsevec3), [Eclipse.waypoints](#eclipsewaypoints), [Eclipse.world](#eclipseworld), [Entity](#entity), [Globals](#globals), [Item](#item), [Level](#level), [ModPE](#modpe), [Player](#player), [Server](#server)


## Block

Legacy Block compatibility helpers. Some definitions only store compatibility metadata; not every method creates or changes a native block.

| Member / signature | Returns | Description |
|---|---|---|
| `defineBlock(id, name)` | none | Registers a legacy block name; does not create a native block. |
| `defineLiquidBlock(id, name)` | none | Registers a legacy liquid name only; does not implement fluid behavior. |
| `getAllBlockIds()` | number[] | Lists block IDs known to the compatibility interface. |
| `getDestroyTime(id)` | number | Reads recorded break time; default 1. |
| `getFriction(id)` | number | Reads recorded friction; default 0.6. |
| `getRenderType(id)` | number | Reads recorded render type. |
| `getTextureCoords()` | number[] | Compatibility placeholder returning four zeros. |
| `setColor(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setDestroyTime(id, time)` | none | Records break time for compatibility; not a native block override. |
| `setExplosionResistance(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setFriction(id, friction)` | none | Records friction metadata. |
| `setLightLevel(id, level)` | none | Records light emission metadata. |
| `setLightOpacity(id, opacity)` | none | Records light opacity metadata. |
| `setRedstoneConsumer(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setRenderLayer(id, layer)` | none | Records a legacy render layer. |
| `setRenderType(id, type)` | none | Records a legacy render type. |
| `setShape(...)` | none | Compatibility no-op. This member is callable but performs no action. |


## Eclipse

Entry point for launcher information, preferences, diagnostic messages and convenience HUD aliases. The API level is independent of the MCPE and launcher version.

| Member / signature | Returns | Description |
|---|---|---|
| `apiVersion` | integer property | Current script API level. |
| `clearHud()` | none | Clears HUD drawings globally. Prefer render.remove for individual elements. |
| `drawRect(id, x?, y?, width?, height?, color?, layer?, screen?, borderPx?, borderColor?)` | none | Convenience alias of hud.rect. |
| `drawText(id, text, x?, y?, color?, scale?, layer?, screen?)` | none | Convenience alias of hud.text. |
| `getApiVersion()` | integer | Reads the API level for compatibility checks. |
| `getFps()` | number | Measured renderer frames per second. |
| `getOption(key, fallback?)` | string | Reads a named setting or the supplied string fallback. |
| `getOptionBool(key, fallback?)` | boolean | Reads a setting as true/false. Default fallback is false. |
| `getTicks()` | number | Current host tick counter; not a frame count or millisecond timestamp. |
| `getVersion()` | string | The running MCPE version, for example 0.14.3. |
| `isOfficial` | boolean property | Whether the current mod is an official mod. |
| `isOfficialMod()` | boolean | Reports official-mod status; cannot grant it. |
| `log(message)` | none | Adds a message to the mod diagnostic log. |
| `showTipMessage(text)` | none | Shows a short client-side tip. |


## Eclipse.anim

Manage interpolated values and visual model animations. Use a stable animation ID and stop unused animations.

| Member / signature | Returns | Description |
|---|---|---|
| `clear()` | none | Clears tween state. |
| `ease(easing, t)` | number | Evaluates the selected easing curve at normalized time t. |
| `get(id, fallback?)` | number | Reads the current interpolated value. |
| `isRunning(id)` | boolean | Reports whether a tween is still active. |
| `playModel(id, part, keyframes, durationMs?, easing?, loop?, scope?, degrees?)` | none | Animates a model part through 2–32 keyframe objects containing rx, ry, rz and optional px, py, pz. Rotation defaults to degrees and scope to player. |
| `playPreset(preset?, scope?)` | none | Plays a named model animation such as wave. |
| `stop(id)` | none | Stops a tween. |
| `stopAllModels()` | none | Stops model animations and resets overrides. |
| `stopModel(id)` | none | Stops the animation identified by id. |
| `tween(id, start, end, durationMs?, easing?, loop?, pingPong?)` | none | Starts interpolating a numeric value. Reuse the ID to read or stop it. |


## Eclipse.api

Discover supported public methods in a running mod. Method names are returned without the Eclipse prefix; use namespace filters such as hud or player.

| Member / signature | Returns | Description |
|---|---|---|
| `docs(namespace?: string)` | string | Returns Markdown documentation and a public method index. |
| `list(namespace?: string)` | string[] | Lists public Eclipse methods, optionally filtered by namespace. |
| `version()` | int | Returns the current numerical Eclipse API version. |


## Eclipse.audio

Runtime playback of authorized audio resources and audio utilities. Prefer existing resources and stop playback when unloading the mod.

| Member / signature | Returns | Description |
|---|---|---|
| `playBase64(data, volume?, loop?)` | boolean | Plays an authorized encoded audio resource; volume defaults to 1. |
| `playFile(path, volume?, loop?)` | boolean | Plays an authorized accessible audio file. |
| `playGameSound(name, volume?, pitch?)` | none | Requests an existing game sound at the player position. Local world only. |
| `playNotes(notes, tempo?, volume?, waveform?)` | none | Requests playback of a supplied note sequence asynchronously. |
| `playTone(frequencyHz?, durationMs?, volume?, waveform?)` | none | Requests a short tone asynchronously. |
| `stopAll()` | none | Stops audio playback. |


## Eclipse.bus

Communicate between active mods using string channels and shared values. Prefix your channel names to avoid collisions and never exchange secrets.

| Member / signature | Returns | Description |
|---|---|---|
| `emit(channel, data)` | none | Sends a message to active mods. Listeners receive bus or bus:CHANNEL notifications with string data. |
| `getShared(key, fallback?)` | string | Reads a shared value using a key. |
| `setShared(key, value)` | none | Sets a shared value. Avoid collisions by choosing a unique key prefix. |


## Eclipse.camera

Control local camera presentation. Restore temporary camera adjustments when the mod is disabled.

| Member / signature | Returns | Description |
|---|---|---|
| `getFov()` | number | Reads the available field of view. |
| `resetFov()` | none | Restores the normal field of view. |
| `setFov(fov)` | none | Requests a field of view adjustment in degrees. |
| `shake(strength?, durationMs?)` | none | Requests a temporary camera shake effect. |
| `togglePerspective()` | none | Toggles camera perspective. |


## Eclipse.chat

Display local messages and observe chat events. Sending a message to a server is subject to runtime restrictions; local commands are not server commands.

| Member / signature | Returns | Description |
|---|---|---|
| `command(name, callback)` | boolean | Registers a local chat command without a description. |
| `message(text)` | none | Displays a local alert. |
| `on(callback)` | none | Registers a callback for typed chat text. |
| `send(text)` | none | Requests sending chat in a permitted local session. |


## Eclipse.cinema

Manage camera keyframes and playback. Intended for local-world visual presentation.

| Member / signature | Returns | Description |
|---|---|---|
| `addCurrent(fov?)` | integer | Adds the current player position and view as a keyframe; returns keyframe count. |
| `addKeyframe(x, y, z, yaw, pitch, fov?)` | integer | Adds a camera keyframe; up to 64 are retained. Returns count. |
| `clear()` | none | Stops playback and removes all keyframes. |
| `isPlaying()` | boolean | Reports whether camera playback is active. |
| `play(durationMs?, loop?)` | boolean | Starts local camera playback; default 4000 ms. |
| `stop()` | none | Stops playback and requests restoration of normal FOV. |


## Eclipse.color

Construct and interpolate color strings for drawing. Hex colors use RGB or ARGB (alpha first), not RGBA.

| Member / signature | Returns | Description |
|---|---|---|
| `hsv(hue, saturation, value, alpha?)` | string | Constructs a color from hue in degrees, saturation and value from 0 to 1, and optional alpha from 0 to 1. |
| `lerp(startColor, endColor, t)` | string | Interpolates between two colors; t ranges from 0 to 1. |
| `rainbow(tick?, speed?)` | string | Converts a supplied tick or progress value into a hue; pass an increasing value to animate it. |
| `rgb(red, green, blue)` | string | Creates a color from 0–255 channel values. |
| `rgba(red, green, blue, alpha)` | string | Creates a color including an alpha channel; all channels range from 0 to 255. |


## Eclipse.commands

Register namespaced-by-convention local chat commands. Command names are case insensitive and must be unique across active mods. Register at load time.

| Member / signature | Returns | Description |
|---|---|---|
| `list()` | string[] | Returns command names registered by the current mod. |
| `register(name, description, callback)` | boolean | Registers a local command; false indicates the name was unavailable or invalid. The shorter register(name, callback) form is also supported. |
| `unregister(name)` | none | Removes a command owned by the current mod. |


## Eclipse.crosshair

Customize the client-side crosshair appearance. Use reset when removing a custom appearance.

| Member / signature | Returns | Description |
|---|---|---|
| `hideVanilla(hidden?)` | none | Hides or restores the native crosshair. |
| `reset()` | none | Restores the crosshair customization defaults. |
| `set(style?, color?, size?, thickness?, gap?)` | none | Configures the crosshair's main visual properties. Sizes are in pixels. |
| `setColor(color)` | none | Sets the crosshair color. |
| `setDot(enabled)` | none | Toggles the center dot. |
| `setDynamic(enabled)` | none | Toggles dynamic crosshair presentation. |
| `setGap(gap)` | none | Changes the gap around the center. |
| `setOutline(enabled, color?)` | none | Toggles and colors the outline. |
| `setSize(size)` | none | Changes its size. |
| `setStyle(style)` | none | Chooses a supported crosshair style. |
| `setThickness(thickness)` | none | Changes its line thickness. |


## Eclipse.customEntity

Configure supported custom entity definitions, visual transforms and behavior in local worlds.

| Member / signature | Returns | Description |
|---|---|---|
| `addPatrolPoint(entityId, x, y, z)` | boolean | Adds a patrol destination to a custom entity's AI. |
| `attachAccessory(entityId, type?, color?, scale?)` | boolean | Adds a supported decorative accessory such as halo. |
| `clearAccessories(entityId?)` | none | Removes accessories; zero clears all. |
| `clearAI(entityId?)` | none | Removes custom AI; zero clears all custom AI. |
| `define(name, definition)` | boolean | Defines a custom entity based on an existing mob. Fields include baseMob, nameTag, health, scale, sx, sy, sz, hitboxW, hitboxH, spin, bobAmp, bobSpeed, pulseAmp, pulseSpeed, fire and immobile. |
| `listDefs()` | string[] | Lists registered custom entity names. |
| `removeAll()` | integer | Requests removal of all tracked custom entities in a local world; returns count. |
| `resetEntityTransform(entityId)` | none | Restores an entity's normal model transform. |
| `setAI(entityId, mode?, speed?, range?, targetId?)` | boolean | Configures supported local custom AI behavior; default mode follow. |
| `setEntityAnim(entityId, spin?, bobAmplitude?, bobSpeed?, pulseAmplitude?, pulseSpeed?)` | boolean | Sets procedural model animation parameters. |
| `setEntityTransform(entityId, sx?, sy?, sz?, rx?, ry?, rz?, tx?, ty?, tz?, visible?)` | boolean | Changes scale, rotation, translation and visibility of a model. |
| `spawn(name, x?, y?, z?)` | boolean | Requests spawning a defined custom entity in a local world. |


## Eclipse.debug

Write diagnostic messages associated with the current mod. Prefer actionable messages rather than printing every tick.

| Member / signature | Returns | Description |
|---|---|---|
| `error(message)` | none | Records an error for investigation. |
| `log(message)` | none | Writes a diagnostic message. |
| `warn(message)` | none | Writes a warning for recoverable problems. |


## Eclipse.device

Read available device and screen information or request short vibration feedback. Hardware availability varies.

| Member / signature | Returns | Description |
|---|---|---|
| `getBattery()` | number | Reads available battery percentage. |
| `getFps()` | number | Reads measured frames per second. |
| `getScreenSize()` | object | Reads screen dimensions. |
| `getTimeMs()` | number | Reads current time in milliseconds. |
| `vibrate(durationMs?)` | none | Requests vibration feedback; hardware support and device settings may prevent it. |


## Eclipse.entity

Inspect entities by their runtime IDs. IDs are valid only while the entity and world still exist; never persist an entity ID between sessions. Gameplay mutations are restricted.

| Member / signature | Returns | Description |
|---|---|---|
| `addEffect(entityId, effectId, durationTicks?, amplifier?, ambient?, particles?)` | boolean | Applies a legacy effect to a local entity. Amplifier zero is level I. |
| `dismount(entityId)` | boolean | Requests that a local entity stop riding. |
| `getAll()` | number[] | Lists currently available runtime entity IDs. Results are snapshots and can become stale. |
| `getCount()` | number | Counts currently available entities. |
| `getHealth(entityId?)` | number | Reads the health of the requested entity. |
| `getMaxHealth()` | number | Reads local player maximum health; this compatibility query ignores entity selection. |
| `getName(entityId?)` | string | Reads the recorded entity name tag. |
| `getNearest(maxDistance?)` | number | Returns nearest other entity ID within 32 units by default; zero means no result. |
| `getPitch()` | number | Compatibility query for local player pitch. |
| `getPos(entityId?)` | object | Returns an object containing x, y and z; defaults to the local player. |
| `getVel(entityId?)` | object | Returns a vector containing the current X, Y and Z velocity components. |
| `getX()` | number | Compatibility query for local player X. |
| `getY()` | number | Compatibility query for local player Y. |
| `getYaw()` | number | Compatibility query for local player yaw. |
| `getZ()` | number | Compatibility query for local player Z. |
| `isSneaking()` | boolean | Compatibility query for local player sneak state. |
| `projectToScreen(entityId)` | object | Projects an entity's world position to screen coordinates. Alternatively pass x, y, z. The result has visible, onScreen, x, y, depth and dist fields. |
| `remove(entityId)` | none | Requests removal of a local entity. |
| `removeAllEffects(entityId)` | boolean | Requests removal of all effects on a local entity. |
| `removeEffect(entityId, effectId)` | boolean | Requests removal of one effect on a local entity. |
| `removeEffects(entityId?)` | none | Removes all effects through the legacy interface. |
| `ride(riderId, mountId)` | boolean | Requests mounting one local entity on another. |
| `setArmor(entityId, slot, itemId, data?)` | boolean | Requests setting an armor slot by numeric slot or supported name. |
| `setCarriedItem(entityId, itemId, count?, data?)` | boolean | Requests changing a local entity's held stack. |
| `setFire(entityId, duration)` | none | Requests a fire duration for an entity in a local world. |
| `setFireTicks(entityId, duration)` | none | Compatibility alias affecting the local player. |
| `setHealth(entityId, health)` | none | Requests a local entity health change. |
| `setImmobile(entityId, immobile)` | none | Enables or disables local entity movement. |
| `setName(entityId, name)` | none | Records and requests a local entity name tag. |
| `setPos(entityId, x, y, z)` | none | Requests positioning of a local entity. |
| `setPosition(entityId, x, y, z)` | none | Legacy compatibility call affecting local player position. |
| `setPositionRelative(entityId, dx, dy, dz)` | none | Moves the local player by an offset; entity argument is retained for compatibility. |
| `setRot(entityId, yaw, pitch)` | none | Sets local player rotation through the compatibility binding. |
| `setSize(entityId, width, height)` | none | Requests a local entity collision size. |
| `setSneaking(entityId, enabled)` | none | Sets local player sneak state through the compatibility binding. |
| `setVel(entityId, vx, vy, vz)` | none | Requests a local entity velocity vector. |
| `setVelX(entityId, value)` | none | Sets local player velocity with Y and Z zero. |
| `setVelY(entityId, value)` | none | Sets local player velocity with X and Z zero. |
| `setVelZ(entityId, value)` | none | Sets local player velocity with X and Y zero. |
| `spawn(typeId, x?, y?, z?, nameTag?)` | boolean | Requests a local legacy mob spawn; coordinates default to the player. |
| `spawnAtAim(typeId, maxDistance?, nameTag?)` | boolean | Requests spawning a mob at the aimed position in a local world. |


## Eclipse.events

Subscribe once during script initialization. Event notifications run on the script host, not on the rendering thread. See the guide for callback arguments and lifecycle behavior.

| Member / signature | Returns | Description |
|---|---|---|
| `clearCancelRules()` | none | Clears registered event rules. |
| `on(eventName, callback)` | none | Registers a callback for the named event. Register once at load; callbacks receive the arguments listed in the lifecycle guide. |
| `setCancelRule(eventName, enabled)` | boolean | Configures cancellation of blockBreak, blockPlace, beforeAttack, itemUse or entityHurt before the event occurs; local world only. |
| `setEntityInvincible(entityId, cancelAttack?, cancelHurt?)` | boolean | Configures outgoing attack and incoming damage cancellation for a local entity; both default to true. |
| `setMobTypeProtected(typeId, cancelAttack?, cancelHurt?)` | boolean | Configures attack and damage cancellation for a legacy mob type in a local world; both default to true. |


## Eclipse.game

Read session information and adjust supported client settings, such as display or sound preferences. Some actions depend on the game version.

| Member / signature | Returns | Description |
|---|---|---|
| `getAutoJump()` | boolean | Reads the auto-jump setting. |
| `getFancyGraphics()` | boolean | Reads the fancy-graphics setting. |
| `getFancySkies()` | boolean | Reads the fancy-skies setting. |
| `getFov()` | number | Reads the available field of view. |
| `getFps()` | int | Returns the current FPS measured by the native renderer. |
| `getGamma()` | number | Reads the current gamma setting. |
| `getLeftHanded()` | boolean | Reads the left-handed controls setting. |
| `getMcpeVersion()` | string | Returns the MCPE version detected at runtime (e.g. 0.14.3 or 0.15.10). |
| `getMusicVolume()` | number | Reads the in-game music-volume setting. |
| `getRenderDistance()` | number | Reads the current render-distance setting. |
| `getSensitivity()` | number | Reads the current input-sensitivity setting. |
| `getServerInfo()` | {host, port, connected} | Returns current server connection information. |
| `getSoundVolume()` | number | Reads the in-game sound-volume setting. |
| `getSplitControls()` | boolean | Reads the split-controls setting. |
| `isMultiplayer()` | boolean | Indicates whether the player is in a multiplayer session. |
| `leaveWorld()` | boolean | Closes the keyboard/menu and leaves the current world or server (0.14.3 and 0.15.10). |
| `setAutoJump(enabled)` | none | Requests changing the auto-jump preference. |
| `setFancyGraphics(enabled)` | none | Requests changing fancy graphics. |
| `setFancySkies(enabled)` | none | Requests changing fancy sky rendering. |
| `setFov(degrees)` | none | Requests changing FOV. |
| `setGamma(value)` | none | Requests changing brightness gamma. |
| `setLeftHanded(enabled)` | none | Requests changing handedness of controls. |
| `setMusicVolume(volume)` | none | Requests setting music volume. |
| `setRenderDistance(chunks)` | none | Requests setting render distance. |
| `setSensitivity(value)` | none | Requests changing game input sensitivity. |
| `setSoundVolume(volume)` | none | Requests changing sound effect volume. |
| `setSplitControls(enabled)` | none | Requests changing split controls. |
| `togglePerspective()` | none | Switches the camera between first and third person. |


## Eclipse.hand

Customize supported first-person hand presentation and animation. Restore defaults on unload.

| Member / signature | Returns | Description |
|---|---|---|
| `reset()` | none | Restores default hand transforms and animations. |
| `setEatAnim(style)` | none | Selects a supported eating animation style. |
| `setHitAnim(intensity, spinDegrees?)` | none | Sets hit animation strength and spin. Also accepts a style string followed by intensity and spin. |
| `setSwordAnim(style, intensity?)` | none | Selects a sword animation style and optional intensity. |
| `setTransform(tx?, ty?, tz?, rx?, ry?, rz?, sx?, sy?, sz?)` | none | Sets hand translation, rotation and scale; default scale is 1. |


## Eclipse.http

Request allowed public HTTP resources asynchronously. Correlate responses with request IDs; handle errors and avoid repeated requests in ticks.

| Member / signature | Returns | Description |
|---|---|---|
| `get(url, requestId?)` | none | Requests an allowed public URL. Register httpResponse and httpError listeners before calling. |
| `post(url, body, contentType?, requestId?)` | none | Performs an allowed public POST with a body and optional content type. Response/error callbacks identify the request by ID. |


## Eclipse.hud

Draw lightweight screen-space text, background rectangles, badges and progress indicators. Coordinates are normalized to the screen. Reuse element IDs to update an existing drawing.

| Member / signature | Returns | Description |
|---|---|---|
| `badge(id, label?, value?, x?, y?, accentColor?, layer?, screen?)` | none | Draws a compact labeled value, such as FPS or a mode indicator. |
| `clear()` | none | Clears HUD drawings globally; prefer removing only the IDs created by your mod. |
| `drawRect(id, x?, y?, width?, height?, color?, layer?, screen?, borderPx?, borderColor?)` | none | Alias of rect. |
| `drawText(id, text, x?, y?, color?, scale?, layer?, screen?)` | none | Alias of text. |
| `getFps()` | number | Reads measured FPS for an informational HUD. |
| `progressBar(id, x?, y?, width?, height?, progress?, fillColor?, backgroundColor?, layer?, screen?)` | none | Draws a progress bar. Progress is a fraction: 0 is empty, 1 is full. |
| `rect(id, x?, y?, width?, height?, color?, layer?, screen?, borderPx?, borderColor?)` | none | Draws a rectangle. Defaults: x=0.02, y=0.12, width=0.25, height=0.06, layer=0, screen=world. Border width is in pixels. |
| `setRect(id, x?, y?, width?, height?, color?, layer?, screen?, borderPx?, borderColor?)` | none | Alias of rect. |
| `setText(id, text, x?, y?, color?, scale?, layer?, screen?)` | none | Alias of text. |
| `text(id, text, x?, y?, color?, scale?, layer?, screen?)` | none | Draws or updates text. Defaults: x=0.02, y=0.14, opaque white, scale=2, layer=10, screen=world. |
| `tip(text)` | none | Shows a client-side tip above the hotbar. |
| `toast(message, color?, durationMs?)` | none | Shows a temporary HUD notification. Default duration is 4000 ms. |


## Eclipse.info

Read metadata about the current mod, the game version and the session's available capabilities.

| Member / signature | Returns | Description |
|---|---|---|
| `fps()` | number | Current measured frames per second. |
| `isMultiplayer()` | boolean | Reports whether the current session is multiplayer. |
| `isSingleplayer()` | boolean | Reports whether the current runtime permits local-world operations. |
| `isVisualOnlyMode()` | boolean | Reports whether only supported visual and informational operations are permitted. |
| `modId()` | string | Current mod identifier. |
| `modName()` | string | Current mod display name. |
| `platform()` | string | Runtime platform identifier. |
| `version()` | string | Current MCPE version. |


## Eclipse.inventory

Inspect held items and inventory slots, or manage inventory in permitted local worlds. An item ID identifies the item; auxiliary data distinguishes variants.

| Member / signature | Returns | Description |
|---|---|---|
| `addItem(itemId, count?, data?)` | boolean | Requests adding a stack in a local world. |
| `clearAll()` | boolean | Requests clearing local inventory. |
| `clearSlot(slot)` | boolean | Requests clearing one local inventory slot. |
| `countItem(itemId, aux?)` | number | Counts matching items; the default aux filter matches any variant. |
| `dropSlot(slot?)` | boolean | Requests dropping the specified slot; defaults to selected slot. |
| `findItem(itemId, aux?)` | number | Searches for a matching item slot. |
| `flashSlot(slot)` | none | Requests visual feedback for a slot. |
| `getArmorValue()` | number | Current armor value. |
| `getSelectedAux()` | number | Held item auxiliary data. |
| `getSelectedCount()` | number | Number of items in the selected stack. |
| `getSelectedId()` | number | Held item ID; 0 indicates no item. |
| `getSelectedName()` | string | Display name of the selected item. |
| `getSelectedSlot()` | number | Selected inventory slot index. |
| `getSize()` | number | Number of available inventory slots. |
| `getSlot(slot)` | object | Returns information for the specified slot. |
| `isHoldingItem()` | boolean | Whether a non-empty item is selected. |
| `selectSlot(slot)` | none | Requests selecting an inventory slot. |
| `setSlot(slot, itemId, count?, data?)` | boolean | Requests setting a local inventory stack. |


## Eclipse.math

Pure numeric helpers for distance, interpolation, angles and clamping. They do not change game state.

| Member / signature | Returns | Description |
|---|---|---|
| `angleTo(x1, z1, x2, z2)` | number | Calculates the facing angle between two horizontal positions. |
| `clamp(value, min, max)` | number | Restricts a value to the inclusive interval between min and max. |
| `dist(x1, y1, z1, x2, y2, z2)` | number | Euclidean distance between two 3D positions. |
| `dist2d(x1, z1, x2, z2)` | number | Distance on the horizontal plane. |
| `lerp(start, end, t)` | number | Linearly interpolates between start and end. t=0 is start and t=1 is end. |


## Eclipse.mobs

Mob-specific queries, appearance, behavior and local-world manipulation. Mob type IDs are the legacy MCPE IDs, not modern Bedrock identifiers.

| Member / signature | Returns | Description |
|---|---|---|
| `addEffect(entityId, effectId, durationTicks?, amplifier?, ambient?, particles?)` | boolean | Applies a legacy effect to a local entity. Amplifier zero is level I. |
| `clearAnim(type?)` | none | Removes procedural animation for a mob type. |
| `countByType(type?, radius?)` | integer | Counts nearby matching mobs; default radius 32. |
| `dismount(entityId)` | boolean | Requests that a local entity stop riding. |
| `freeze(type?, radius?, frozen?)` | integer | Requests immobilizing or unfreezing matching local mobs; returns matching count. |
| `getByType(type?, radius?)` | object[] | Returns nearby matching mobs with id, typeId, x, y, z, dist, health and maxHealth. |
| `heal(type?, radius?, health?)` | integer | Requests setting matching local mob health; returns matching count. |
| `ignite(type?, radius?, duration?)` | integer | Requests setting matching local mobs on fire. |
| `kill(type?, radius?)` | integer | Requests removing matching local mobs. |
| `launch(type?, radius?, verticalVelocity?, outwardVelocity?)` | integer | Requests moving matching local mobs upward and optionally outward. |
| `pull(type?, radius?, strength?)` | integer | Requests drawing matching local mobs toward the player. |
| `removeAllEffects(entityId)` | boolean | Requests removal of all effects on a local entity. |
| `removeEffect(entityId, effectId)` | boolean | Requests removal of one effect on a local entity. |
| `ride(riderId, mountId)` | boolean | Requests mounting one local entity on another. |
| `setAnim(type?, spin?, bobAmplitude?, bobSpeed?, pulseAmplitude?, pulseSpeed?)` | none | Sets procedural animation for a mob type. |
| `setArmor(entityId, slot, itemId, data?)` | boolean | Requests setting an armor slot by numeric slot or supported name. |
| `setCarriedItem(entityId, itemId, count?, data?)` | boolean | Requests changing a local entity's held stack. |
| `setHitbox(type?, radius?, width?, height?)` | integer | Requests changing matching local mobs' collision dimensions. |
| `setNameTag(type?, radius?, text?)` | integer | Requests setting name tags of matching local mobs. |
| `spawn(type?, x?, y?, z?, nameTag?)` | boolean | Requests spawning a named or identified legacy mob in a local world. |
| `spawnWave(type?, count?, radius?, nameTag?)` | integer | Requests spawning a group of local mobs around the player; returns count. |


## Eclipse.model

Apply supported visual transforms to model parts or mob types. Transform support depends on the active Minecraft version.

| Member / signature | Returns | Description |
|---|---|---|
| `applyPose(preset?, scope?)` | none | Applies a named model pose; reset restores the pose. |
| `clearMob(type?)` | none | Removes overrides for one mob type. |
| `clearPart(part, scope?)` | none | Removes an override for a model part; default scope both. |
| `reset()` | none | Clears player model overrides and model animations. |
| `resetMobs()` | none | Clears mob model transforms. |
| `setMob(type, transform)` | none | Applies a transform object with scale, sx/sy/sz, rx/ry/rz, tx/ty/tz and visible. Alternatively pass scaleX, scaleY, scaleZ. |
| `setMobOffset(type, x, y, z)` | none | Sets a mob model translation. |
| `setMobRotation(type, rx, ry, rz)` | none | Sets a mob model rotation. |
| `setMobScale(type, sx, sy?, sz?)` | none | Sets scale per axis; omitted axes use sx. |
| `setMobVisible(type, visible)` | none | Changes visual visibility for a mob type. |
| `setOffset(part, x, y, z, scope?)` | none | Offsets a named model part. |
| `setPart(part, transform)` | none | Applies a part object containing rx/ry/rz, px/py/pz, scope, deg, mode and visible. Positional rotations are also accepted in radians. |
| `setRotation(part, rx, ry, rz, scope?)` | none | Sets a named model part's rotation in degrees. |
| `setVisible(part, visible, scope?)` | none | Shows or hides a named model part. |


## Eclipse.net

Read server/session information and manage client-side chat presentation.

| Member / signature | Returns | Description |
|---|---|---|
| `addChatFilter(id, pattern)` | none | Adds a local chat-display filter. |
| `clearChatFilters()` | none | Removes all chat-display filters. |
| `getServer()` | object | Returns host, port, connected and isMultiplayer fields. |
| `isMultiplayer()` | boolean | Reports whether local-world permissions are unavailable. |
| `removeChatFilter(id)` | none | Removes a filter by ID. |


## Eclipse.options

Read preferences declared by a mod. Values are stored as text; typed getters convert the value and apply a fallback when necessary.

| Member / signature | Returns | Description |
|---|---|---|
| `get(key, fallback?)` | string | Reads the string value of a preference. Default fallback is an empty string. |
| `getBool(key, fallback?)` | boolean | Interprets true or 1 as true; the fallback is used when the option is absent. |
| `getNumber(key, fallback?)` | number | Converts the option to a number. Missing or invalid text returns the fallback (0 by default). |


## Eclipse.packets

Advanced network-related APIs. Availability and permission depend on runtime policy and protocol version. These are not a general-purpose network or raw-memory interface.

| Member / signature | Returns | Description |
|---|---|---|
| `blockOutgoing(packetId)` | none | Registers an outgoing custom-packet filter subject to runtime policy. |
| `clearBlocked()` | none | Clears outgoing packet filters. |
| `clearRegistered()` | none | Releases this mod's custom packet registrations. |
| `isSafeId(packetId)` | boolean | Reports whether an ID is within the supported custom range; this does not grant permission to send it. |
| `parseChannel(data)` | object | Returns channel and payload strings from a received custom message. |
| `reader(hexData)` | object | Creates a sequential reader with readByte, readBool, readShort, readInt, readFloat, readString and remaining methods. |
| `register(packetId)` | boolean | Requests registration of a custom packet ID for this mod. |
| `SAFE_MAX_ID` | number property | Upper boundary of the supported custom packet ID range (253). |
| `SAFE_MIN_ID` | number property | Lower boundary of the supported custom packet ID range (208). |
| `send(packetId, data, isHex?)` | boolean | Requests sending custom data subject to packet registration and runtime policy. |
| `sendChannel(packetId, channel, payload)` | boolean | Requests sending a custom channel message subject to runtime policy. |
| `setMonitorOutgoing(enabled)` | none | Requests monitoring outgoing packet notifications. |
| `unblockOutgoing(packetId)` | none | Removes an outgoing filter. |
| `unregister(packetId)` | none | Releases a custom packet registration. |
| `writer()` | object | Creates a writer with writeByte, writeBool, writeShort, writeInt, writeFloat, writeString, toHex, size and send. Write methods return the writer. |


## Eclipse.particles

Create and manage visual particle effects. Keep counts and lifetimes small to avoid unnecessary frame cost.

| Member / signature | Returns | Description |
|---|---|---|
| `beam(x1, y1, z1, x2, y2, z2, count?, color?, size?, lifetimeMs?)` | none | Draws particles along a world-space line. |
| `burst(x, y, z, count?, color?, speed?, size?, lifetimeMs?, gravity?)` | none | Creates a burst of visual particles. |
| `clear()` | none | Clears custom visual particles. |
| `getCount()` | integer | Counts active custom particles. |
| `native(typeId, x, y, z, vx?, vy?, vz?, data?)` | none | Requests an existing game particle in a local world. |
| `ring(x, y, z, radius?, count?, color?, size?, lifetimeMs?)` | none | Creates a ring of visual particles. |
| `spawn(x, y, z, vx?, vy?, vz?, color?, size?, lifetimeMs?, gravity?, shape?)` | none | Creates a custom particle with a world position and velocity. |


## Eclipse.player

Read the local player's position, rotation, health and gameplay state. Mutating player state is restricted to local-world use. Check inWorld before reading gameplay information.

| Member / signature | Returns | Description |
|---|---|---|
| `addLevels(amount)` | none | Requests adding local player experience levels. |
| `addXp(amount)` | none | Requests adding local player experience points. |
| `eat(foodPoints, saturation?)` | none | Requests applying food values in a local world. |
| `exhaust(amount)` | none | Requests adding local player exhaustion. |
| `getArmorValue()` | number | Current armor value. |
| `getDimension()` | number | Legacy dimension identifier. |
| `getEntity()` | number | Runtime ID of the local player's entity. |
| `getGameMode()` | number | Legacy game mode identifier. |
| `getHealth()` | number | Current health points, not heart count. |
| `getLevel()` | integer | Reads experience level. |
| `getMaxHealth()` | number | Maximum health points. |
| `getPitch()` | number | Vertical view angle in degrees. |
| `getPos()` | object | Snapshot containing x, y and z in world units. |
| `getSpeed()` | number | Returns the current player movement speed. |
| `getX()` | number | Player X coordinate. |
| `getXpProgress()` | number | Reads progress toward the next level. |
| `getY()` | number | Player Y coordinate. |
| `getYaw()` | number | Horizontal view angle in degrees. |
| `getZ()` | number | Player Z coordinate. |
| `heal(amount)` | none | Requests healing local player by amount. |
| `inWorld()` | boolean | Whether the local player is in an active world. |
| `isAlive()` | boolean | Whether the player is alive. |
| `isCreative()` | boolean | Returns true when the player is in Creative mode. |
| `isFlying()` | boolean | Returns true when the player is flying. |
| `isHurt()` | boolean | Whether the player is in the hurt state. |
| `isInWater()` | boolean | Whether the player is in water. |
| `isInWaterOrRain()` | boolean | Whether the player is in water or rain. |
| `isOnFire()` | boolean | Whether the player is on fire. |
| `isPlayer(entityId)` | boolean | Tests whether ID belongs to the local player. |
| `isSneaking()` | boolean | Whether the player is sneaking. |
| `isSprinting()` | boolean | Whether the player is sprinting. |
| `isSurvival()` | boolean | Returns true when the player is in Survival mode. |
| `jump()` | none | Makes the player jump (singleplayer only). |
| `resetFov()` | none | Requests restoring normal FOV. |
| `respawn()` | none | Respawns the player and closes open screens/keyboard (singleplayer only). |
| `setFireTicks(duration)` | none | Requests setting local player fire duration. |
| `setFov(degrees)` | none | Requests a local-world FOV override. |
| `setGameMode(mode)` | none | Requests changing local game mode. |
| `setHealth(health)` | none | Requests raising health to the specified value; does not lower health. |
| `setPos(x, y, z)` | none | Requests moving the local player to a position. |
| `setPosition(x, y, z)` | none | Alias for setPos. |
| `setPositionRelative(dx, dy, dz)` | none | Requests moving the local player by an offset. |
| `setRot(yaw, pitch)` | none | Requests changing local player view angles. |
| `setSneaking(enabled)` | none | Requests changing local player sneak state. |
| `setSpeed(speed: number)` | none | Sets the player movement speed (singleplayer only). |
| `setSprinting(enabled)` | none | Requests changing local player sprint state. |
| `setVelocity(vx, vy, vz)` | none | Requests setting local player velocity. |
| `setVelX(value)` | none | Requests setting X velocity and zeroing Y/Z. |
| `setVelY(value)` | none | Requests setting Y velocity and zeroing X/Z. |
| `setVelZ(value)` | none | Requests setting Z velocity and zeroing X/Y. |
| `swing()` | none | Plays the player arm swing animation. |


## Eclipse.raycast

Query the block or entity in the viewing direction. Always check whether the result reports a hit before using its coordinates or ID.

| Member / signature | Returns | Description |
|---|---|---|
| `block(maxDistance?)` | object | Queries the aimed-at block; check the hit flag before using the reported coordinates. Default distance is 10 world units. |
| `entity(maxDistance?)` | object | Queries the aimed-at entity; check the hit result before accessing an ID. Default distance is 12 world units. |


## Eclipse.registry

Manage Eclipse custom content definitions and recipes for local-world experiments. These are not modern Bedrock native content registries.

| Member / signature | Returns | Description |
|---|---|---|
| `addRecipe(id, resultId, resultCount, resultData, ingredients)` | boolean | Registers a custom recipe with up to 16 ingredient objects: id, count (default 1), and aux (default -1, any variant). |
| `canCraft(id)` | boolean | Tests whether the local inventory meets a custom recipe. |
| `craft(id)` | boolean | Requests crafting a registered recipe in a local world. |
| `defineBlock(id, definition)` | boolean | Registers a custom block backed by an existing block. Fields include baseBlockId, baseData, name, dropCustomItem, dropItemId, dropCount, glowColor and showLabel. |
| `defineItem(id, definition)` | boolean | Registers a custom item backed by an existing item. Fields include baseId, aux, name, heal, effectId, effectDuration and effectAmp. |
| `getBlockAt(x, y, z)` | string or null | Reads a tracked custom block ID at the given location. |
| `giveItem(id, count?)` | boolean | Requests giving a registered custom item to the local player. |
| `listBlocks()` | string[] | Lists registered custom block IDs. |
| `listItems()` | string[] | Lists registered custom item IDs. |
| `listRecipes()` | string[] | Lists registered recipe IDs. |
| `placeBlock(id, x, y, z)` | boolean | Requests placing a registered custom block in a local world. |
| `removeBlockAt(x, y, z)` | boolean | Removes a custom block tracking entry; does not itself destroy the native block. |


## Eclipse.render

General screen-space drawing, including text, shapes, images and layout helpers. Layer numbers determine draw order; screen filters determine where a drawing appears.

| Member / signature | Returns | Description |
|---|---|---|
| `badge(id, text, x?, y?, textColor?, background?, options?)` | none | Draws a compact badge. Options: scale, layer, screen, borderColor. |
| `circle(id, x?, y?, radius?, color?, filled?, thickness?, segments?, layer?, screen?)` | none | Draws a circle or filled disk. Radius is screen-relative; segments control smoothness. |
| `clear()` | none | Clears HUD drawings globally; use individual removal for ordinary cleanup. |
| `getScreenSize()` | object | Returns screen dimensions. |
| `gradientRect(id, x?, y?, width?, height?, color1?, color2?, horizontal?, layer?, screen?)` | none | Draws a two-color rectangular gradient. |
| `image(id, textureId, x?, y?, width?, height?, color?, rotation?, layer?, screen?)` | none | Draws an image using a texture ID that has already been registered. |
| `line(id, x1, y1, x2, y2, thickness?, color?, layer?, screen?)` | none | Draws a line between two normalized screen positions; thickness is in pixels. |
| `measureText(text, scale?, maxWidth?, lineSpacing?)` | object | Measures text layout before drawing. Useful for fitting translated labels. |
| `panel(id, x?, y?, width?, height?, background?, borderColor?, borderPx?, layer?, screen?)` | none | Draws a bordered panel background. |
| `progressBar(id, x, y, width, height, progress, fillColor?, background?, options?)` | none | Draws a progress bar with progress between 0 and 1. Options: layer, screen, borderPx, borderColor. |
| `rect(id, x?, y?, width?, height?, color?, layer?, screen?, borderPx?, borderColor?)` | none | Draws a screen rectangle; the default screen filter is always. |
| `remove(id)` | none | Removes the text/rectangle drawing associated with the mod's ID. |
| `text(id, text, x?, y?, color?, scale?, layer?, screen?)` | none | Draws or updates screen text; the default screen filter is always. |
| `textBox(id, text, x?, y?, maxWidth?, color?, background?, borderColor?, scale?, padding?, alignment?, layer?, screen?)` | none | Draws text with a fitting background; useful when labels vary in length. |
| `textEx(id, text, x?, y?, color?, scale?, options?)` | none | Draws styled text. Options: maxWidth, align, shadow, lineSpacing, layer, screen, scale. Also accepts those first six layout options positionally after scale. |


## Eclipse.render3d

Draw shapes attached to world-space positions rather than the screen. Coordinates are measured in world units; use these for indicators and local-world tools.

| Member / signature | Returns | Description |
|---|---|---|
| `blockBox(id, x, y, z, color?, width?)` | none | Draws an outline at a block position. |
| `box(id, x1, y1, z1, x2, y2, z2, color?, width?, layer?)` | none | Draws a world-space box between two corners. |
| `clear()` | none | Clears 3D drawings. Use individual IDs where possible. |
| `line(id, x1, y1, z1, x2, y2, z2, color?, width?, layer?)` | none | Draws a line in world space. |
| `remove(id)` | none | Removes a 3D drawing by ID. |
| `ring(id, x, y, z, radius?, color?, segments?, width?)` | none | Draws a ring at a world position. |
| `sphere(id, x, y, z, radius?, color?, segments?, width?)` | none | Draws a spherical outline. |
| `text(id, text, x, y, z, color?, scale?)` | none | Draws a text marker in world space. |


## Eclipse.screen

Read the current game screen and distinguish menus from active gameplay. Use this to avoid updating game-only HUDs in menus.

| Member / signature | Returns | Description |
|---|---|---|
| `getCurrent()` | string | Current screen identifier. Avoid assuming every version uses the same set of identifiers. |
| `isInGame()` | boolean | Whether a world is loaded; can remain true while chat or inventory is open. Use getCurrent or the hud_only render filter to detect the gameplay HUD. |
| `isMenu()` | boolean | Whether no world is loaded; not a check for every overlay or menu. |
| `isOptionsScreen()` | boolean | Indicates the options screen. |
| `isPauseScreen()` | boolean | Indicates the pause screen. |
| `isPlayScreen()` | boolean | Indicates the play screen. |
| `isStartScreen()` | boolean | Indicates the game's start screen. |


## Eclipse.settings

Declare editable options dynamically or update existing preferences. Prefer a bundle manifest for static configuration. Register options once, not every tick.

| Member / signature | Returns | Description |
|---|---|---|
| `addCategory(name)` | string | Selects a category for subsequent option registration. |
| `addChoice(key, title, choices, defaultValue?, category?)` | string | Adds an option with a list of possible strings and returns the selected value. |
| `addSlider(key, title, min?, max?, step?, defaultValue?, category?)` | number | Adds a slider with numerical limits and returns its effective value. |
| `addText(key, title, defaultValue?, category?)` | string | Adds a text option and returns the saved text. |
| `addToggle(key, title, defaultValue?, category?)` | boolean | Adds a boolean setting and returns its effective saved value. |
| `get(key, fallback?)` | string | Reads the current option as text. |
| `getAll()` | object | Returns a snapshot of all of the mod's option keys and text values. |
| `getBool(key, fallback?)` | boolean | Reads a boolean preference. |
| `getNumber(key, fallback?)` | number | Reads a numerical preference. |
| `onChange(callback)` | none | Listens for settings changes; the callback receives key and value as strings. |
| `reset(key)` | string | Restores one setting to its default and returns the resulting value. |
| `resetAll()` | number | Restores the mod settings and returns the number reset. |
| `set(key, value)` | none | Updates an existing option. Store values in the representation appropriate to the option. |


## Eclipse.shader

Apply supported visual shader effects. Shader availability varies by renderer and device. Handle errors and remove an effect when it is no longer needed.

| Member / signature | Returns | Description |
|---|---|---|
| `clear()` | none | Clears shader effects. |
| `getError(id)` | string | Reads a reported shader error; an empty string indicates no reported error. |
| `remove(id)` | none | Removes the effect with the specified ID. |
| `set(id, source, layer?, screen?)` | none | Requests a custom shader effect. Support depends on the renderer. |
| `setParam(id, index, x?, y?, z?, w?)` | none | Updates a shader parameter vector. |
| `setPreset(id, preset?, strength?, color?, layer?, screen?)` | boolean | Applies a supported preset visual effect. |


## Eclipse.sky

Adjust local sky, cloud and fog presentation. Visual time is not the authoritative world time.

| Member / signature | Returns | Description |
|---|---|---|
| `reset()` | none | Restores default sky presentation. |
| `setCloudColor(color)` | none | Overrides local cloud tint. |
| `setFogColor(color)` | none | Overrides local fog tint. |
| `setFogDistance(distance)` | none | Requests a visual fog-distance override. |
| `setFullbright(enabled)` | none | Toggles the supported full-bright visual setting. |
| `setSkyColor(color)` | none | Overrides the local sky tint. |
| `setVisualTime(time)` | none | Accepts day, noon, sunset, night, midnight, sunrise, or a numeric day-cycle fraction. Does not change authoritative world time. |


## Eclipse.storage

Small, persistent, per-mod key/value storage. Store strings, use stable keys, and write only when values change.

| Member / signature | Returns | Description |
|---|---|---|
| `clear()` | none | Removes all persisted values belonging to the current mod; use sparingly. |
| `get(key, fallback?)` | string | Reads a persistent mod value; supplies the fallback when not present. |
| `has(key)` | boolean | Legacy key-presence query; in API 3 it may not reflect values written with set. For portable code, prefer get with a fallback. |
| `keys()` | string[] | Legacy key listing; in API 3 it may not reflect values written with set. |
| `remove(key)` | none | Deletes the requested key from the mod's storage. |
| `set(key, value)` | boolean | Stores a text value under a stable key. Check success when saving important data. |


## Eclipse.texture

Create or load texture resources for custom drawing. Keep texture IDs stable and release unused resources; use small, appropriately sized images.

| Member / signature | Returns | Description |
|---|---|---|
| `createChecker(id, width?, height?, cellSize?, color1?, color2?, smooth?)` | boolean | Creates a checkerboard texture; choose small positive dimensions. |
| `createFromBase64(id, data, smooth?)` | boolean | Loads an authorized encoded image as a texture. |
| `createFromFile(id, path, smooth?)` | boolean | Loads a permitted local image resource; paths remain subject to launcher restrictions. |
| `createPixels(id, width, height, pixels, smooth?)` | boolean | Creates a texture from a list of width × height pixel colors in row order. Dimensions are limited to 1–256 pixels. |
| `createSolid(id, width?, height?, color?)` | boolean | Creates a simple solid-color texture resource. |
| `exists(id)` | boolean | Tests whether the texture ID exists. |
| `remove(id)` | none | Releases a texture ID. |


## Eclipse.time

Read time values for elapsed-time measurements, clocks and HUD display.

| Member / signature | Returns | Description |
|---|---|---|
| `clock()` | string | Current formatted clock time. |
| `date()` | string | Current formatted date. |
| `nowMs()` | number | Current time in milliseconds. |
| `uptimeMs()` | number | Elapsed session time in milliseconds; system clock adjustments can affect it. |


## Eclipse.timer

Schedule callbacks for later script ticks. Delays are milliseconds and approximate; a timer does not create a separate thread.

| Member / signature | Returns | Description |
|---|---|---|
| `clearInterval(id)` | none | Cancels a repeating timer. |
| `clearTimeout(id)` | none | Cancels the timer with this ID. |
| `setInterval(callback, intervalMs?)` | number | Schedules a repeating callback. Timing is approximate and driven by host ticks. |
| `setTimeout(callback, delayMs?)` | number | Schedules a one-shot callback. Keep the returned timer ID to cancel it. |
| `ticks()` | number | Returns the host tick count. |


## Eclipse.touch

Inspect touch state and create small interactive screen-space widgets. Register widget events instead of polling in tight loops.

| Member / signature | Returns | Description |
|---|---|---|
| `addBall(id, label, x?, y?, radius?, options?)` | none | Creates a circular touch widget; draggable by default. Options: textColor, bgColor, borderColor, scale, draggable, layer, screen. |
| `addButton(id, label, x?, y?, width?, height?, options?)` | none | Creates a rectangular touch widget. Options: textColor, bgColor, borderColor, scale, draggable, layer, screen. |
| `clear()` | none | Removes all script touch widgets. |
| `getPos(id)` | object | Reads widget state with exists, x and y fields. |
| `getX()` | number | Reads current normalized touch X. |
| `getY()` | number | Reads current normalized touch Y. |
| `isDown()` | boolean | Reports whether touch is down. |
| `remove(id)` | none | Removes a touch widget by ID. |


## Eclipse.touchCircle

Customize the displayed touch indicator: style, color, radius and progress appearance. A style change does not alter underlying touch behavior.

| Member / signature | Returns | Description |
|---|---|---|
| `hideVanilla(hidden?)` | none | Hides or restores the native touch indicator. |
| `reset()` | none | Restores touch indicator customization defaults. |
| `set(style?, color?, fillColor?, progressColor?, radius?, thickness?, showProgress?, pulse?)` | none | Configures the custom displayed touch indicator. |
| `setColor(color, fillColor?)` | none | Updates the indicator and optional fill color. Alpha is the first component of ARGB. |
| `setProgressColor(color)` | none | Sets the progress indicator color. |
| `setPulse(enabled)` | none | Toggles the pulse appearance. |
| `setRadius(radius)` | none | Changes the displayed radius in pixels. |
| `setStyle(style)` | none | Chooses a supported indicator style. |
| `setThickness(thickness)` | none | Changes the displayed outline thickness. |


## Eclipse.ui

Interact with the client's interface and build small in-game panels. Panel coordinates are normalized, and button positions are relative to their panel. UI methods do not imply permission to perform gameplay actions.

| Member / signature | Returns | Description |
|---|---|---|
| `addButton(panelId, buttonId, label?, x?, y?, width?, height?, background?, accent?)` | none | Adds a panel-relative button. Listen for widgetTap to handle interaction. |
| `addProgressBar(id, x?, y?, width?, height?, progress?, fillColor?, background?)` | none | Draws a progress indicator with a fractional value from 0 to 1. |
| `chatMessage(text)` | none | Displays a local chat message. |
| `clearChat()` | none | Clears local chat messages. |
| `closeAll()` | boolean | Closes the mod menu, keyboard, and current game screen. |
| `closeKeyboard()` | boolean | Closes the Android and MCPE virtual keyboard. |
| `closeModMenu()` | boolean | Closes the in-game Eclipse mod menu. |
| `closeScreen()` | boolean | Closes the keyboard and the current MCPE screen, returning to the HUD. |
| `createPanel(id, title?, x?, y?, width?, height?, background?, borderColor?)` | none | Creates a screen-space panel. Sizes and positions are normalized. |
| `flashSlot(slot)` | none | Highlights an inventory slot. |
| `getCurrentScreen()` | string | Returns the current MCPE screen name (e.g. hud_screen, chat_screen, pause_screen). |
| `getGuiScale()` | number | Reads the current native GUI scale. |
| `getHideGui()` | boolean | Reads the native GUI visibility state. |
| `hideGui(hidden: boolean)` | none | Hides or shows the native MCPE interface. |
| `removePanel(id)` | none | Removes a panel by ID. |
| `setGuiScale(scale)` | none | Requests a change to the GUI scale. |
| `setHideGui(hidden)` | none | Requests native GUI visibility; restore it when your mod no longer requires the override. |
| `setPanelVisible(id, visible?)` | none | Shows or hides the requested panel. |
| `showChat(text: string)` | none | Displays a local client chat message. |
| `showTip(text: string)` | none | Displays a tip above the hotbar. |
| `systemMessage(text)` | none | Displays a local system message. |
| `tip(text)` | none | Displays a game tip. |
| `toast(text: string, hexColor?: string, durationMs?: int)` | none | Displays a styled floating notification in the Eclipse HUD. |


## Eclipse.uiAnim

Animate screen elements and transitions. Durations use milliseconds; screen-space coordinates are normalized.

| Member / signature | Returns | Description |
|---|---|---|
| `animateRect(id, x1, y1, w1, h1, x2, y2, w2, h2, color, durationMs, easing?, loop?, pingPong?, layer?)` | none | Animates a rectangle between two normalized layouts. |
| `animateText(id, text, x1, y1, x2, y2, scale1, scale2, color, durationMs, easing?, loop?, pingPong?, layer?)` | none | Animates text position and scale. |
| `clear()` | none | Clears UI animations and active transition. |
| `setScreenTransition(style?, durationMs?, color?)` | none | Sets the screen transition effect; off disables it. |
| `stop(id)` | none | Stops a named UI animation. |
| `triggerTransition(style?, durationMs?, color?)` | none | Starts a requested screen transition such as fade. |


## Eclipse.vec3

Construct and calculate three-dimensional vectors. Coordinates use the game's axis conventions.

| Member / signature | Returns | Description |
|---|---|---|
| `create(x?, y?, z?)` | object | Creates a vector with x, y and z components. |
| `dist(x1, y1, z1, x2, y2, z2)` | number | Computes the length of the difference between two 3D positions. |
| `lookDir(yaw?, pitch?)` | object | Returns a look-direction vector from view angles; defaults to current player angles. |


## Eclipse.waypoints

Place world-space markers at chosen positions. Give markers unique IDs and remove them when leaving a world.

| Member / signature | Returns | Description |
|---|---|---|
| `add(id, name?, x?, y?, z?, color?)` | none | Adds or updates a named world-space marker; supply explicit coordinates for reproducibility. |
| `clear()` | none | Clears waypoints. Prefer individual removal during cleanup. |
| `list()` | array | Lists registered waypoints. |
| `remove(id)` | none | Removes the marker with the specified ID. |


## Eclipse.world

Query the active world, block IDs, metadata, entities and game state. Use integer coordinates for block queries. World modification operations are local-world features.

| Member / signature | Returns | Description |
|---|---|---|
| `canSeeSky(x, y, z)` | boolean | Tests whether the position has sky visibility. |
| `destroyBlock(x, y, z)` | none | Requests replacing a local-world block with air. |
| `explode(x, y, z, radius?, fire?)` | none | Requests an in-game explosion in a local world. |
| `fill(x1, y1, z1, x2, y2, z2, blockId, data?)` | integer | Requests filling a bounded local block region; returns count. |
| `getAddress()` | string | Compatibility placeholder returning an empty string. |
| `getBiome()` | object | Returns available current biome information: id, temperature, snow and humid. |
| `getBlock(x, y, z)` | number | Alias for getTile. |
| `getBrightness(x, y, z)` | number | Reads the light/brightness value exposed by the game. |
| `getData(x, y, z)` | number | Returns the block's auxiliary data/metadata. |
| `getDifficulty()` | number | Current difficulty setting. |
| `getEntitiesInRadius(x, y, z, radius?)` | object[] | Returns nearby entity snapshots including ID, type, coordinates, distance and health. Avoid frequent large-radius polling. |
| `getGameMode()` | number | Current legacy game mode. |
| `getHeightAt(x, z)` | integer | Reads available terrain height. |
| `getNearestEntity(radius?)` | object or null | Returns a nearby entity snapshot excluding the local player, or null when none was found. |
| `getSeed()` | number | Reads available world seed; may be unavailable. |
| `getTile(x, y, z)` | number | Returns the legacy block ID at integer coordinates; air is 0. |
| `getTime()` | number | Current world time in game ticks. |
| `inWorld()` | boolean | Whether a world is active. |
| `isAir(x, y, z)` | boolean | Tests whether the requested position contains air. |
| `isSingleplayer()` | boolean | Reports whether local-world operations are currently allowed. |
| `replace(x1, y1, z1, x2, y2, z2, fromId, toId, toData?)` | integer | Requests replacing matching blocks in a bounded local region. |
| `setBlock(x, y, z, blockId, data?)` | none | Alias for setTile. |
| `setDifficulty(difficulty)` | none | Requests changing local difficulty. |
| `setGameMode(mode)` | none | Requests changing local game mode. |
| `setNightMode(enabled)` | none | Requests changing the local game's night setting. |
| `setTile(x, y, z, blockId, data?)` | none | Requests setting a local block. |
| `setTime(ticks)` | none | Requests changing local world time. |
| `sphere(x, y, z, radius, blockId, data?, hollow?)` | integer | Requests creating a bounded block sphere in a local world. |


## Entity

Legacy entity-ID-based compatibility helpers. Prefer Eclipse.entity for new mods.

| Member / signature | Returns | Description |
|---|---|---|
| `addEffect(entityId, effectId, durationTicks?, amplifier?, ambient?, particles?)` | none | Requests adding an effect in a local world; amplifier zero means level I. |
| `getAll()` | number[] | Lists currently known runtime entity IDs. |
| `getAnimalAge(entityId)` | number | Reads recorded animal age, not necessarily game state. |
| `getArmor(entityId, slot)` | number | Reads the recorded armor item ID. |
| `getArmorCustomName(entityId, slot)` | string | Reads a recorded armor slot name. |
| `getArmorDamage(entityId, slot)` | number | Reads the recorded armor damage value. |
| `getEntityTypeId(entityId?)` | number | Reads the legacy entity type ID. |
| `getExtraData(entityId, key)` | string | Reads compatibility metadata; missing keys return empty text. |
| `getHealth(entityId?)` | number | Reads entity health. |
| `getItemEntityCount(entityId?)` | number | Placeholder returning 1. |
| `getItemEntityData(entityId?)` | number | Placeholder returning 0. |
| `getItemEntityId(entityId?)` | number | Placeholder returning 0. |
| `getMaxHealth(entityId?)` | number | Reads maximum entity health. |
| `getMobSkin(entityId)` | string | Reads recorded skin name. |
| `getNameTag(entityId?)` | string | Reads a recorded name tag. |
| `getPitch(entityId?)` | number | Reads the entity's vertical view angle. |
| `getRenderType(entityId)` | number | Reads recorded entity render type. |
| `getRider(entityId)` | number | Reads recorded rider ID; 0 if absent. |
| `getRiding(entityId)` | number | Reads recorded mount ID; 0 if absent. |
| `getTarget(entityId)` | number | Reads recorded target ID. |
| `getUniqueId(entityId?)` | string | Returns the entity runtime ID as text; not a persistent UUID. |
| `getVelX(entityId?)` | number | Reads X velocity. |
| `getVelY(entityId?)` | number | Reads Y velocity. |
| `getVelZ(entityId?)` | number | Reads Z velocity. |
| `getX(entityId?)` | number | Reads the entity's X position. |
| `getY(entityId?)` | number | Reads the entity's Y position. |
| `getYaw(entityId?)` | number | Reads the entity's horizontal view angle. |
| `getZ(entityId?)` | number | Reads the entity's Z position. |
| `isSneaking(entityId?)` | boolean | Reports whether the entity is sneaking. |
| `remove(entityId)` | none | Requests removing a local entity. |
| `removeAllEffects(entityId?)` | none | Requests clearing a local entity's effects. |
| `removeEffect(entityId, effectId)` | none | Requests removing a local entity's selected effect. |
| `rideAnimal(riderId, mountId)` | none | Records a riding relationship for compatibility. |
| `setAnimalAge(entityId, age)` | none | Records animal age metadata. |
| `setArmor(entityId, slot, itemId, damage?)` | none | Records armor metadata; use Eclipse.entity.setArmor for native requests. |
| `setArmorCustomName(entityId, slot, name)` | none | Records armor name metadata. |
| `setCape(entityId, cape)` | none | Records cape metadata; not a native cape rendering implementation. |
| `setCarriedItem(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setCollisionSize(entityId, width, height)` | none | Requests local entity collision dimensions. |
| `setExtraData(entityId, key, value)` | boolean | Stores compatibility text metadata for the session. |
| `setFireTicks(entityId, duration)` | none | Requests fire duration for a local entity. |
| `setHealth(entityId, health)` | none | Requests changing local entity health. |
| `setImmobile(entityId, enabled)` | none | Requests immobilizing a local entity. |
| `setMaxHealth(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setMobSkin(entityId, skin)` | none | Records a skin name through legacy compatibility. |
| `setNameTag(entityId, name)` | none | Records name and requests applying it in a local world. |
| `setPosition(entityId, x, y, z)` | none | Requests repositioning a local entity. |
| `setPositionRelative(entityId, dx, dy, dz)` | none | Requests moving a local entity relative to its current position. |
| `setRenderType(entityId, type)` | none | Records render type metadata. |
| `setRot(entityId, yaw, pitch)` | none | Requests changing local entity rotation. |
| `setSneaking(entityId, enabled)` | none | Compatibility call affecting local player sneak state. |
| `setTarget(entityId, targetId)` | none | Records target metadata; does not establish native AI. |
| `setVelX(entityId, value)` | none | Requests changing X velocity while preserving other components. |
| `setVelY(entityId, value)` | none | Requests changing Y velocity while preserving other components. |
| `setVelZ(entityId, value)` | none | Requests changing Z velocity while preserving other components. |
| `spawnMob(x, y, z, typeId?, nameTag?)` | number | Legacy spawn request; returns 1 if accepted, 0 otherwise, not a confirmed entity ID. |


## Globals

Legacy convenience aliases and interpreter-specific helpers. Prefer explicit namespaces in new mods.

| Member / signature | Returns | Description |
|---|---|---|
| `addItemInventory(itemId, count?, data?)` | none | Legacy alias of Player.addItemInventory. |
| `bl_setMobSkin(entityId, skin)` | none | Legacy alias of Entity.setMobSkin. |
| `bl_spawnMob(x, y, z, typeId?, nameTag?)` | number | Legacy alias of Entity.spawnMob. |
| `clearInterval(timerId)` | none | Cancels a repeating timer. |
| `clearTimeout(timerId)` | none | Cancels a scheduled timer. |
| `clientMessage(text)` | none | Displays a message in the local client chat. |
| `explode(x, y, z, radius?, fire?)` | none | Legacy alias of Level.explode; local world only. |
| `getCarriedItem()` | number | Reads current held item ID. |
| `getLevel()` | object | Returns the legacy Level namespace, not experience level. |
| `getPitch(entityId?)` | number | Legacy entity pitch query. |
| `getPlayerEnt()` | number | Returns the local player's current entity ID. |
| `getPlayerX()` | number | Reads the local player's X coordinate. |
| `getPlayerY()` | number | Reads the local player's Y coordinate. |
| `getPlayerZ()` | number | Reads the local player's Z coordinate. |
| `getTile(x, y, z)` | number | Gets the block ID at the provided world coordinates. |
| `getYaw(entityId?)` | number | Legacy entity yaw query. |
| `preventDefault()` | none | Compatibility no-op. It cannot cancel a queued event. |
| `print(text)` | none | Writes a diagnostic message using the legacy logger. |
| `rideAnimal(riderId, mountId)` | none | Legacy alias of Entity.rideAnimal. |
| `setInterval(callback, intervalMs?)` | number | Schedules a repeating callback and returns timer ID. |
| `setNightMode(enabled)` | none | Legacy local night-mode request. |
| `setPosition(entityId, x, y, z)` | none | Legacy alias of Entity.setPosition. |
| `setPositionRelative(entityId, dx, dy, dz)` | none | Legacy alias of Entity.setPositionRelative. |
| `setRot(entityId, yaw, pitch)` | none | Legacy local entity rotation request. |
| `setTile(x, y, z, blockId, data?)` | none | Legacy local block placement request. |
| `setTimeout(callback, delayMs?)` | number | Schedules a one-shot callback and returns timer ID. |
| `setVelX(entityId, value)` | none | Legacy X velocity request. |
| `setVelY(entityId, value)` | none | Legacy Y velocity request. |
| `setVelZ(entityId, value)` | none | Legacy Z velocity request. |
| `spawnChicken(x, y, z, typeId?, nameTag?)` | number | Legacy spawnMob alias, not an automatic chicken type selector. |
| `spawnCow(x, y, z, typeId?, nameTag?)` | number | Legacy spawnMob alias, not an automatic cow type selector. |
| `spawnPigZombie(x, y, z, typeId?, nameTag?)` | number | Legacy spawnMob alias, not an automatic pig-zombie type selector. |


## Item

Legacy Item compatibility helpers, including item names, metadata and recipes. Use the modern inventory/registry namespaces for new mods when possible.

| Member / signature | Returns | Description |
|---|---|---|
| `addCraftRecipe(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `addFurnaceRecipe(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `addShapedRecipe(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `defineArmor(id, texture, textureIndex, name)` | none | Records an armor item name; no native armor is defined. |
| `defineThrowable(id, texture, textureIndex, name)` | none | Records a throwable item name only. |
| `getCustomThrowableRenderType(id)` | number | Reads recorded throwable render type. |
| `getMaxDamage(id)` | number | Reads recorded maximum damage; default 0. |
| `getMaxStackSize(id)` | number | Reads recorded maximum stack size; default 64. |
| `getName(id)` | string | Reads known item name by ID; metadata and translation flags are not used. |
| `getTextureCoords()` | number[] | Placeholder returning four zeros. |
| `getUseAnimation(id)` | number | Reads recorded use animation type. |
| `internalNameToId(name)` | number | Looks up a known item name. |
| `isValidItem(id)` | boolean | Tests whether ID is positive, not whether the game actually registers it. |
| `setCategory(id, category)` | none | Records creative category metadata. |
| `setEnchantType(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setHandEquipped(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setMaxDamage(id, damage)` | none | Records maximum damage metadata. |
| `setProperties(id, properties)` | none | Records properties as text; does not apply native item behavior. |
| `setStackedByData(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setUseAnimation(id, animation)` | none | Records use-animation metadata. |
| `translatedNameToId(name)` | number | Uses the same compatibility lookup as internalNameToId. |


## Level

Legacy world and block compatibility helpers. Prefer Eclipse.world in new scripts.

| Member / signature | Returns | Description |
|---|---|---|
| `addParticle(typeId, x, y, z, vx?, vy?, vz?, data?)` | none | Requests a game particle in a local world. |
| `biomeIdToName(id)` | string | Converts a known legacy biome ID to a name. |
| `canSeeSky(x?, y?, z?)` | boolean | Compatibility placeholder returning true. |
| `destroyBlock(x, y, z, drop?)` | none | Requests destroying a local block; drop defaults to true. |
| `dropItem(x?, y?, z?, range?, itemId?, count?, data?)` | number | Placeholder returning zero; does not drop an item. |
| `explode(x, y, z, radius?, fire?)` | none | Requests a local in-game explosion. |
| `getAddress()` | string | Placeholder returning empty text; use Eclipse.net.getServer for connection information. |
| `getBiome(x?, z?)` | number | Placeholder returning biome ID 1. |
| `getBiomeName(x?, z?)` | string | Placeholder returning Plains. |
| `getBlock(x, y, z)` | number | Alias for getTile. |
| `getBrightness(x?, y?, z?)` | number | Placeholder returning 15. |
| `getChestSlot(x, y, z, slot)` | number | Reads recorded chest item ID, not live inventory. |
| `getChestSlotCount(x, y, z, slot)` | number | Reads recorded chest stack count. |
| `getChestSlotCustomName(x, y, z, slot)` | string | Reads recorded chest slot name. |
| `getChestSlotData(x, y, z, slot)` | number | Reads recorded chest item data. |
| `getData(x, y, z)` | number | Reads the block metadata at integer coordinates. |
| `getDifficulty()` | number | Reads world difficulty. |
| `getFurnaceSlot(x, y, z, slot)` | number | Reads recorded furnace item ID. |
| `getFurnaceSlotCount(x, y, z, slot)` | number | Reads recorded furnace stack count. |
| `getFurnaceSlotData(x, y, z, slot)` | number | Reads recorded furnace item data. |
| `getGameMode()` | number | Reads the active legacy game mode. |
| `getGrassColor(x, z)` | number | Reads recorded RGB grass tint. |
| `getLightningLevel()` | number | Reads available lightning level. |
| `getRainLevel()` | number | Reads available rain level. |
| `getSignText(x, y, z, line)` | string | Reads recorded sign text. |
| `getSpawnerEntityType(x, y, z)` | number | Reads recorded mob spawner type; default 32. |
| `getTile(x, y, z)` | number | Reads the legacy block ID; 0 represents air. |
| `getTime()` | number | Reads the world time in game ticks. |
| `getWorldDir()` | string | Returns fixed local_world compatibility identifier, not a filesystem path. |
| `getWorldName()` | string | Returns fixed Local World compatibility label. |
| `inWorld()` | boolean | Reports whether a world is active. |
| `isSingleplayer()` | boolean | Reports whether local-world operations are allowed. |
| `playSound(x, y, z, name, volume?, pitch?)` | none | Requests playing an existing game sound in a local world. |
| `playSoundEnt(entityId, name, volume?, pitch?)` | none | Requests playing an existing game sound at an entity's position. |
| `setBlock(x, y, z, blockId, data?)` | none | Alias for setTile. |
| `setChestSlot(x, y, z, slot, itemId, data?, count?)` | none | Records chest stack metadata; does not edit native inventory. |
| `setChestSlotCustomName(x, y, z, slot, name)` | none | Records chest stack name metadata. |
| `setDifficulty(difficulty)` | none | Requests local difficulty change. |
| `setFurnaceSlot(x, y, z, slot, itemId, data?, count?)` | none | Records furnace stack metadata; does not edit native inventory. |
| `setGameMode(mode)` | none | Requests local game mode change. |
| `setGrassColor(x, z, rgb)` | none | Records grass tint metadata. |
| `setLightningLevel(level)` | none | Records and requests a local lightning level. |
| `setNightMode(enabled)` | none | Requests local night mode. |
| `setRainLevel(level)` | none | Records and requests a local rain level. |
| `setSignText(x, y, z, line, text)` | none | Records sign text without editing a native sign. |
| `setSpawn(x, y, z)` | none | Requests changing local world spawn. |
| `setSpawnerEntityType(x, y, z, typeId)` | none | Records spawner type metadata. |
| `setTile(x, y, z, blockId, data?)` | none | Requests setting a local block. |
| `setTime(ticks)` | none | Requests changing local world time. |
| `spawnChicken(x, y, z, typeId?, nameTag?)` | number | Legacy alias of spawnMob; it does not select a separate type automatically. |
| `spawnCow(x, y, z, typeId?, nameTag?)` | number | Legacy alias of spawnMob; pass explicit type to spawn a cow. |
| `spawnMob(x, y, z, typeId?, nameTag?)` | number | Legacy mob spawn request; returns 1 if accepted, 0 otherwise, not an entity ID. |


## ModPE

Legacy client utilities and script data. The compatibility layer is partial; older BlockLauncher APIs are not automatically equivalent.

| Member / signature | Returns | Description |
|---|---|---|
| `dumpVtable(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `getBytesFromTexturePack(path?)` | number[] | Placeholder returning an empty array. |
| `getI18n(key)` | string | Reads compatibility translation; unknown keys return the key. |
| `getLanguage()` | string | Returns the current system locale identifier. |
| `getMinecraftVersion()` | string | Running MCPE version. |
| `getVersion()` | string | Compatibility version query; returns the MCPE version. |
| `langEdit(key, text)` | none | Records a compatibility translation. |
| `leaveGame(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `log(message)` | none | Writes a diagnostic log message. |
| `openInputStreamFromTexturePack(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `overrideTexture(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `readData(key)` | string | Reads previously stored legacy mod data. |
| `removeData(key)` | none | Removes a saved legacy mod data value. |
| `resetFov()` | none | Requests restoration of normal field of view. |
| `resetImages(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `saveData(key, value)` | none | Stores a string through the legacy mod data interface. |
| `selectLevel(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setCamera(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setFoodItem(id, texture, textureIndex, foodPoints, name, maxStack?)` | none | Records item name and stack size only; does not implement food behavior. |
| `setFov(degrees)` | none | Requests local-world FOV adjustment. |
| `setGameSpeed(ticksPerSecond)` | none | Requests changing local game tick speed. |
| `setGuiBlocks(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setItem(id, texture, textureIndex, name, maxStack?)` | none | Records item name and stack size without registering native content. |
| `setItems(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setTerrain(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `setUiRenderDebug(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `showTipMessage(text)` | none | Displays a client-side tip message. |
| `takeScreenshot(...)` | none | Compatibility no-op. This member is callable but performs no action. |


## Player

Legacy local player helpers. Prefer Eclipse.player for new scripts.

| Member / signature | Returns | Description |
|---|---|---|
| `addExp(amount)` | none | Adds to compatibility experience metadata. |
| `addItemCreativeInv(itemId, count?, data?)` | none | Adds to the compatibility inventory, not the native creative inventory. |
| `addItemInventory(itemId, count?, data?)` | none | Adds items through legacy inventory compatibility. |
| `canFly()` | boolean | Reports recorded flight permission or creative mode. |
| `clearInventorySlot(slot)` | none | Clears a recorded inventory entry. |
| `enchant(slot, typeId, level?)` | boolean | Records an enchantment; does not change a native enchantment. |
| `getArmorSlot(slot)` | number | Reads recorded armor ID. |
| `getArmorSlotDamage(slot)` | number | Reads recorded armor damage. |
| `getCarriedItem()` | number | Reads the held item ID. |
| `getCarriedItemCount()` | number | Reads the number of items in the held stack. |
| `getCarriedItemData()` | number | Reads auxiliary item data for the held stack. |
| `getDimension()` | number | Reads current legacy dimension. |
| `getEnchantments(slot)` | object[] | Reads recorded enchantments containing type and level. |
| `getEntity()` | number | Returns the local player's runtime entity ID. |
| `getExhaustion()` | number | Reads recorded exhaustion. |
| `getExp()` | number | Reads compatibility experience value. |
| `getGameMode()` | number | Reads local player game mode. |
| `getHealth()` | number | Reads current health points. |
| `getHunger()` | number | Reads recorded hunger. |
| `getInventorySlot(slot)` | number | Reads recorded slot item ID. |
| `getInventorySlotCount(slot)` | number | Reads recorded slot count. |
| `getInventorySlotData(slot)` | number | Reads recorded slot data. |
| `getItemCustomName(slot)` | string | Reads recorded item name. |
| `getLevel()` | number | Reads recorded experience level. |
| `getMaxHealth()` | number | Reads maximum health. |
| `getName(entityId?)` | string | Reads recorded entity name; default Player. |
| `getPitch()` | number | Reads view pitch in degrees. |
| `getPointedBlockData()` | number | Reads data for block below player, not a raycast. |
| `getPointedBlockId()` | number | Reads ID for block below player, not a raycast. |
| `getPointedBlockSide()` | number | Placeholder returning 1. |
| `getPointedBlockX()` | number | Returns floored local player X. |
| `getPointedBlockY()` | number | Returns floored player Y minus one. |
| `getPointedBlockZ()` | number | Returns floored local player Z. |
| `getPointedEntity()` | number | Placeholder returning 0. |
| `getPointedVecX()` | number | Returns player X, not a raycast position. |
| `getPointedVecY()` | number | Returns player Y, not a raycast position. |
| `getPointedVecZ()` | number | Returns player Z, not a raycast position. |
| `getPos()` | object | Returns player position with x, y, z. |
| `getSaturation()` | number | Reads recorded saturation. |
| `getScore()` | number | Reads compatibility score. |
| `getSelectedSlotId()` | number | Reads the selected slot index. |
| `getX()` | number | Reads the local player's X coordinate. |
| `getY()` | number | Reads the local player's Y coordinate. |
| `getYaw()` | number | Reads view yaw in degrees. |
| `getZ()` | number | Reads the local player's Z coordinate. |
| `heal(amount)` | none | Requests healing local player. |
| `inWorld()` | boolean | Reports whether a world is active. |
| `isFlying()` | boolean | Reads recorded flight state. |
| `isPlayer(entityId)` | boolean | Tests whether ID is the local player. |
| `isSneaking()` | boolean | Reads local sneak state. |
| `isSprinting()` | boolean | Reads local sprint state. |
| `resetFov()` | none | Requests restoring normal FOV. |
| `setArmorSlot(slot, itemId, damage?)` | none | Records armor stack metadata. |
| `setCanFly(enabled)` | none | Records flight permission, does not grant native flight. |
| `setExhaustion(value)` | none | Records exhaustion metadata. |
| `setExp(value)` | none | Records experience metadata. |
| `setFireTicks(duration)` | none | Requests local player fire duration. |
| `setFlying(enabled)` | none | Records flight state; not native flight control. |
| `setFov(degrees)` | none | Requests local-world FOV change. |
| `setGameMode(mode)` | none | Requests local game mode change. |
| `setHealth(health)` | none | Requests setting local player health. |
| `setHunger(value)` | none | Records hunger metadata. |
| `setInventorySlot(slot, itemId, count?, data?)` | none | Records inventory stack metadata. |
| `setItemCustomName(slot, name)` | none | Records inventory slot name. |
| `setLevel(level)` | none | Records experience level metadata. |
| `setPos(x, y, z)` | none | Requests local player positioning. |
| `setPosition(x, y, z)` | none | Alias for setPos. |
| `setPositionRelative(dx, dy, dz)` | none | Requests moving local player by an offset. |
| `setRot(yaw, pitch)` | none | Requests local view rotation. |
| `setSaturation(value)` | none | Records saturation metadata. |
| `setSelectedSlotId(slot)` | none | Records selected slot metadata. |
| `setSneaking(enabled)` | none | Requests changing local player sneak state. |
| `setSprinting(enabled)` | none | Requests changing local player sprint state. |
| `setVelocity(vx, vy, vz)` | none | Requests local player velocity. |
| `setVelX(value)` | none | Requests X velocity and zeroes Y/Z. |
| `setVelY(value)` | none | Requests Y velocity and zeroes X/Z. |
| `setVelZ(value)` | none | Requests Z velocity and zeroes X/Y. |


## Server

Legacy server connection information and messaging. Prefer Eclipse.game and Eclipse.net for session queries.

| Member / signature | Returns | Description |
|---|---|---|
| `getAddress()` | string | Compatibility placeholder returning empty text. |
| `getAllPlayerNames()` | string[] | Compatibility placeholder containing Player. |
| `getAllPlayers()` | number[] | Compatibility list containing local player ID only. |
| `getPort()` | number | Compatibility placeholder returning 19132. |
| `joinServer(...)` | none | Compatibility no-op. This member is callable but performs no action. |
| `sendChat(text)` | none | Requests sending chat in a permitted local session. |


## ModPE constants

These legacy gameplay constants are available in Lua, Python and JavaScript through their named tables (for example `BlockFace.UP`) and through `Eclipse.constants`. They describe the old MCPE versions; do not mix them with modern Bedrock identifiers.

### ChatColor

`BEGIN` = `§`, `BLACK` = `§0`, `DARK_BLUE` = `§1`, `DARK_GREEN` = `§2`, `DARK_AQUA` = `§3`, `DARK_RED` = `§4`, `DARK_PURPLE` = `§5`, `GOLD` = `§6`, `GRAY` = `§7`, `DARK_GRAY` = `§8`, `BLUE` = `§9`, `GREEN` = `§a`, `AQUA` = `§b`, `RED` = `§c`, `LIGHT_PURPLE` = `§d`, `YELLOW` = `§e`, `WHITE` = `§f`, `BOLD` = `§l`, `RESET` = `§r`

### ItemCategory

`INTERNAL` = 0, `MATERIAL` = 1, `DECORATION` = 2, `TOOL` = 3, `FOOD` = 4

### ParticleType

`bubble` = 1, `crit` = 2, `smoke` = 3, `explode` = 4, `evaporation` = 5, `flame` = 6, `lava` = 7, `smoke2` = 8, `redstone` = 9, `itemBreak` = 10, `snowballpoof` = 11, `largeexplode` = 12, `hugeexplosion` = 13, `mobFlame` = 14, `heart` = 15, `terrain` = 16, `suspendedTown` = 17, `portal` = 18, `splash` = 19, `waterWake` = 20, `dripWater` = 21, `dripLava` = 22, `fallingDust` = 23, `spell` = 24, `spell2` = 25, `spell3` = 26, `ink` = 27, `slime` = 28, `rainSplash` = 29, `happyVillager` = 30, `angryVillager` = 31, `note` = 32, `enchantmenttable` = 33, `hugeexplosionSeed` = 34, `cloud` = 35

### EntityType

`CHICKEN` = 10, `COW` = 11, `PIG` = 12, `SHEEP` = 13, `WOLF` = 14, `VILLAGER` = 15, `MUSHROOM_COW` = 16, `SQUID` = 17, `RABBIT` = 18, `BAT` = 19, `IRON_GOLEM` = 20, `SNOW_GOLEM` = 21, `OCELOT` = 22, `ZOMBIE` = 32, `CREEPER` = 33, `SKELETON` = 34, `SPIDER` = 35, `PIG_ZOMBIE` = 36, `SLIME` = 37, `ENDERMAN` = 38, `SILVERFISH` = 39, `CAVE_SPIDER` = 40, `GHAST` = 41, `LAVA_SLIME` = 42, `BLAZE` = 43, `ZOMBIE_VILLAGER` = 44, `PLAYER` = 63, `ITEM` = 64, `PRIMED_TNT` = 65, `FALLING_BLOCK` = 66, `EXPERIENCE_POTION` = 68, `EXPERIENCE_ORB` = 69, `FISHING_HOOK` = 77, `ARROW` = 80, `SNOWBALL` = 81, `EGG` = 82, `PAINTING` = 83, `MINECART` = 84, `FIREBALL` = 85, `THROWN_POTION` = 86, `BOAT` = 90, `LIGHTNING_BOLT` = 93, `SMALL_FIREBALL` = 94

### EntityRenderType

`unknownItem` = 0, `tnt` = 1, `human` = 2, `player` = 3, `item` = 4, `chicken` = 5, `cow` = 6, `mushroomCow` = 7, `pig` = 8, `sheep` = 9, `wolf` = 10, `villager` = 11, `zombie` = 12, `zombiePigman` = 13, `skeleton` = 14, `spider` = 15, `silverfish` = 16, `creeper` = 17, `slime` = 18, `enderman` = 19, `arrow` = 20, `egg` = 21, `snowball` = 22, `painting` = 23, `fallingTile` = 24, `minecart` = 25, `boat` = 26, `squid` = 27, `bat` = 28, `ghast` = 29, `lavaSlime` = 30, `blaze` = 31, `ironGolem` = 32, `snowGolem` = 33, `ocelot` = 34, `rabbit` = 35, `villagerZombie` = 36, `witch` = 37, `fireball` = 38, `smallFireball` = 39, `thrownPotion` = 40, `expPotion` = 41, `experienceOrb` = 42, `fishHook` = 43, `lightningBolt` = 44, `camera` = 45, `map` = 46

### ArmorType

`helmet` = 0, `chestplate` = 1, `leggings` = 2, `boots` = 3

### MobEffect

`movementSpeed` = 1, `movementSlowdown` = 2, `digSpeed` = 3, `digSlowdown` = 4, `damageBoost` = 5, `heal` = 6, `harm` = 7, `jump` = 8, `confusion` = 9, `regeneration` = 10, `damageResistance` = 11, `fireResistance` = 12, `waterBreathing` = 13, `invisibility` = 14, `blindness` = 15, `nightVision` = 16, `hunger` = 17, `weakness` = 18, `poison` = 19, `wither` = 20, `healthBoost` = 21, `absorption` = 22, `saturation` = 23, `effectIds` = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]

### DimensionId

`NORMAL` = 0, `NETHER` = 1

### BlockFace

`DOWN` = 0, `UP` = 1, `NORTH` = 2, `SOUTH` = 3, `WEST` = 4, `EAST` = 5

### UseAnimation

`normal` = 0, `bow` = 4

### Enchantment

`PROTECTION` = 0, `FIRE_PROTECTION` = 1, `FEATHER_FALLING` = 2, `BLAST_PROTECTION` = 3, `PROJECTILE_PROTECTION` = 4, `THORNS` = 5, `RESPIRATION` = 6, `DEPTH_STRIDER` = 7, `AQUA_AFFINITY` = 8, `SHARPNESS` = 9, `SMITE` = 10, `BANE_OF_ARTHROPODS` = 11, `KNOCKBACK` = 12, `FIRE_ASPECT` = 13, `LOOTING` = 14, `EFFICIENCY` = 15, `SILK_TOUCH` = 16, `UNBREAKING` = 17, `FORTUNE` = 18, `POWER` = 19, `PUNCH` = 20, `FLAME` = 21, `INFINITY` = 22, `LUCK_OF_THE_SEA` = 23, `LURE` = 24

### EnchantType

`all` = 16383, `weapon` = 16, `bow` = 32, `hoe` = 64, `shears` = 128, `flintAndSteel` = 256, `axe` = 512, `pickaxe` = 1024, `shovel` = 2048, `fishingRod` = 4096, `book` = 16383

### BlockRenderLayer

`opaque` = 0, `alpha` = 1, `alpha_single_side` = 2, `alpha_seasons` = 3, `blend` = 4, `water` = 5, `doubleside` = 6, `far` = 7, `seasons_far` = 8, `seasons_far_alpha` = 9, `opaque_seasons` = 10
