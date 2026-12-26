# Eclipse Launcher — Mod Developer Guide

**Launcher 1.0.1-stable · Script API 3 · Lua, JavaScript (ES6) and Python**

Eclipse provides a shared scripting API and a compatibility layer for
ModPE/BlockLauncher scripts. This guide targets MCPE 0.14.3 and 0.15.10 on
ARM32 and the ARM64 compatibility runtime.

- [Public binding reference](api-reference.md) — method signatures, arguments, return values, restrictions and constants.
- [ModPE compatibility and migration](modpe.md)
- [Worked examples in all three languages](examples.md)
- [Advanced API concepts](advanced.md) — structured definitions, visual effects, touch widgets, packets and compatibility.
- [MCP for AI coding assistants](https://m4theuswtfkkj.github.io/eclipse-api-docs/mcp.html) — search the same public reference from your editor.

## Before you begin

A mod is a script that asks Eclipse to perform supported operations.
It does not need to include any launcher code, Minecraft binaries, or
external libraries. Start with a single script, then use a ZIP bundle
when you want to distribute multiple scripts or configuration together.

A useful mental model is **load → register → react → clean up**:

1. At load time, declare preferences and register callbacks.
2. When the player joins a world or an event occurs, read the available state.
3. Update only the resources your mod owns.
4. When the player leaves or disables the mod, release temporary drawings and effects.

## 1. Language compatibility

All three languages expose the same public API names, argument order,
return conventions, events, timers and permission rules. You can choose
the language that is most comfortable for you without having to learn
a different set of Eclipse methods.

| Extension | Language | Available language features |
|---|---|---|
| `.lua` | Lua | Core Lua, string, table, math and bit32. No package/require, file or OS libraries. |
| `.js` | JavaScript | Interpreted ES6 subset. Not Node.js or a browser. |
| `.py` | Python | Restricted Python subset. Not CPython; no pip, arbitrary imports or native extensions. |

Use positional arguments and the exact case of the method name. All three
languages use dot-style calls (including Lua: `Eclipse.hud.text(...)`, not
`Eclipse.hud:text(...)`). The shared API accepts normal strings, booleans,
numbers, arrays/lists, objects/tables/dictionaries and callbacks. A returned
array is zero-indexed in JS/Python and one-indexed in Lua. Returned data
objects are JS objects, Lua tables or Python dictionaries. Object results
containing callable methods support dot-style method access in Python.

For Lua arguments, a table with contiguous integer keys starting at one
becomes an array; a keyed table becomes an object. An empty Lua table is
treated as an object. Preserve booleans as true/false or True/False, rather
than strings. Null/undefined values are represented as nil in Lua and None
in Python. Identity of converted data objects is not guaranteed across
calls; treat data results as snapshots. Language built-ins (such as print) may differ. Only the public
APIs listed here are intended for portable third-party mods.

External mods are sandboxed. Multiplayer restricts external mods to
permitted visual/information operations; gameplay mutations are restricted
to local worlds. Game features may differ between versions. A method may
return a fallback or do nothing when unavailable, even though it exists in
all three languages. API equivalence is not a guarantee of identical
Minecraft behavior on every build.

## 2. Your first mod

Save a UTF-8 text file with the appropriate extension, import it in the
launcher's **Mods** page, enable it and enter a local world.

### Lua

```lua
-- @name Hello Eclipse
-- @version 1.0
-- @minApi 3
-- @versions 0.14.3, 0.15.10
Eclipse.events.on("worldJoin", function()
    Eclipse.ui.showChat("Hello! MCPE " .. Eclipse.getVersion())
end)
```

### JavaScript (ES6)

```js
// @name Hello Eclipse
// @version 1.0
// @minApi 3
// @versions 0.14.3, 0.15.10
Eclipse.events.on("worldJoin", () => {
    Eclipse.ui.showChat("Hello! MCPE " + Eclipse.getVersion());
});
```

### Python

```python
# @name Hello Eclipse
# @version 1.0
# @minApi 3
# @versions 0.14.3, 0.15.10
def welcome():
    Eclipse.ui.showChat("Hello! MCPE " + Eclipse.getVersion())

Eclipse.events.on("worldJoin", welcome)
```

The message appears when the world-join event is delivered. Enabling a mod
after joining a world does not necessarily replay that event. For a complete working example, follow the [FPS HUD tutorial](examples.md#2-build-an-fps-hud). It demonstrates options, a persistent HUD toggle, a chat command, an input shortcut and cleanup.

## 3. Metadata and packaging

Place metadata in comments within the first 40 lines. Use `//` in JS,
`--` in Lua, and `#` in Python.

| Directive | Meaning |
|---|---|
| `@name` | Display name. |
| `@author` / `@authors` | Author names. |
| `@description` | Short description. |
| `@version` | Mod version, independent of the launcher. |
| `@versions` | Supported MCPE versions, separated by commas, semicolons or whitespace. |
| `@minApi` / `@api` | Minimum Eclipse API level. |
| `@maxApi` | Maximum API level; 0 means no declared maximum. |
| `@category` | Mod category (e.g. HUD, Visual, Utility). |
| `@icon` | Relative icon path in a bundle. |
| `@option` | Option in `type\|key\|title\|default` format. |

Example: `@option boolean|showHud|Show HUD|true`. Keep keys and IDs stable
across mod updates.

To distribute multiple mods, ZIP the scripts with `manifest.json`
(or `eclipse-bundle.json`) at the root. Paths are relative to the archive.
Example:

```json
{
  "id": "my_bundle",
  "name": "My Bundle",
  "version": "1.0",
  "authors": ["Your name"],
  "minApiVersion": 3,
  "mods": [
    {
      "id": "hello_eclipse",
      "name": "Hello Eclipse",
      "type": "lua",
      "script": "hello.lua",
      "defaultEnabled": true,
      "supportedVersions": ["0.14.3", "0.15.10"],
      "options": [
        {"key": "showHud", "title": "Show HUD", "type": "boolean", "default": "true"},
        {"key": "scale", "title": "Scale", "type": "slider", "min": 1, "max": 3, "step": 0.1, "default": "2"},
        {"key": "style", "title": "Style", "type": "choice", "choices": ["simple", "full"], "default": "simple"}
      ]
    }
  ]
}
```

Additional bundle fields: `description`, `icon`, `maxApiVersion`,
`changelog`, `releasedAt`, `releaseChannel`. Each mod can also declare
`authors`, `description`, `icon`, `version`, `category`,
`minApiVersion`, `maxApiVersion`, and `downloadUrl` for URL-based
installation. Option fields include `category`, `minValue`, `maxValue`,
`stepValue`, and `defaultValue`. See the [bundle packaging tutorial](examples.md#3-package-a-mod-bundle). A manifest does not
grant official privileges.

## 4. Lifecycle and events

Register callbacks once, at script load, with
`Eclipse.events.on(eventName, callback)`. Multiple callbacks can listen
to the same event. The host ticks at approximately 20 Hz, including in
menus; ticks are not render frames. Prefer events to polling. Global
legacy callbacks and aliases are documented in [ModPE](modpe.md).

| Event | Arguments in order |
|---|---|
| `tick` | tick counter |
| `worldJoin`, `worldLeave`, `unload` | none |
| `optionChange` | key, value (string) |
| `keybind` | phase, code |
| `attack` | attacker, target |
| `destroyBlock`, `startDestroyBlock` | x, y, z, face |
| `useItem` | x, y, z, itemId, blockId, face, itemData, blockData (some may be 0) |
| `chat` | message submitted by the local player, including a dot command |
| `chatReceived` | sender, received message (does not execute local commands) |
| `entityHurt` | attacker (possibly 0), victim, damage, canceled (optional; present for cancelable notifications) |
| `death` | attacker (possibly 0), victim |
| `screenChange` | current screen, previous screen |
| `touch` | action, x, y |
| `longPress`, `doubleTap` | x, y |
| `swipe` | direction, dx, dy, x, y |
| `widgetTap` | id |
| `widgetDrag` | id, x, y |
| `serverConnect` | host, port |
| `serverDisconnect` | none |
| `blockBreak`, `blockPlace` | x, y, z, face, cancelled |
| `beforeAttack` | attacker, target, cancelled |
| `itemUse` | itemId, aux, cancelled |
| `packetReceived` | packet ID, two hook-provided strings |
| `packetSent` | packet ID |
| `bus` | channel, data |
| `bus:CHANNEL` | data |
| `httpResponse` | request ID, status, body |
| `httpError` | request ID, error |
| `customBlockBreak` | custom ID, x, y, z |
| `customItemUse` | custom ID, itemId, aux |

Event availability depends on the MCPE version and the active game session. Events are queued
notifications, not synchronous cancellation hooks. Returning false or calling
legacy `preventDefault()` does not cancel an action that already occurred.
Boolean event arguments are booleans in API 3 across all interpreters.

`worldJoin` indicates that player state is available; `worldLeave` indicates
that it has been cleared. `screenChange` reports the actual current and
previous game screens (including opening and closing chat or inventory).
A loaded world can remain active while a menu is displayed. Use
`Eclipse.screen.getCurrent()` for the current screen, for example
`in_game_play_screen`, `chat_screen` or `pause_screen`. The optional
fourth `entityHurt` argument is a boolean; do not require it in legacy
three-argument callbacks.

Example: clean up only your own HUD on world exit.

```lua
Eclipse.events.on("worldLeave", function()
    Eclipse.render.remove("coords")
end)
```

## 5. HUD and rendering

| Method | Positional arguments and defaults |
|---|---|
| `Eclipse.hud.text` | id, text, x=0.02, y=0.14, color="#FFFFFFFF", scale=2, layer=10, screen="world" |
| `Eclipse.hud.rect` | id, x=0.02, y=0.12, width=0.25, height=0.06, color="#9912131C", layer=0, screen="world", borderPx=0, borderColor="#00000000" |
| `Eclipse.render.text` | same as hud.text, default screen="always" |
| `Eclipse.render.rect` | same as hud.rect, default screen="always", color="#CC12141E" |
| `Eclipse.render.panel` | id, x, y, width, height, background, borderColor, borderPx, layer, screen |
| `Eclipse.render.remove` | id |
| `Eclipse.hud.toast` | message, color="#FF6366F1", durationMs=4000 |
| `Eclipse.hud.getFps` | no arguments; current FPS |

HUD position and size are normalized (0–1, top-left origin). Colors use
#RRGGBB or #AARRGGBB (alpha first). Higher layers render above lower layers.
Use stable distinct IDs for text and background. HUD text/rectangle IDs
are scoped to the mod. Reusing an ID updates the element.

| Screen filter | Visibility |
|---|---|
| `world` / `in_game` | While a world is loaded, including chat and inventory. |
| `hud_only` / `world_only` | Only the active gameplay HUD, not chat, inventory or pause. |
| `always` / `all` / `*` | Any screen. |
| `menu` / `out_of_game` | When no world is loaded. |
| `none` | Hidden. |
| A screen identifier (e.g. `chat_screen`) | Case-insensitive match against the current screen name. |

For controls or a HUD that must disappear in chat, explicitly use
`hud_only`. Interactive widgets follow their screen filter for both
drawing and input.

Avoid global `hud.clear()`, `render.clear()` and `Eclipse.clearHud()`
when you only want to remove your own element. Use `render.remove(id)` for text and rectangles; for other resources, use the matching removal method in their namespace.
Additional shape, text-measurement, text-box, image and 3D rendering methods
are listed in the [binding reference](api-reference.md).

### Position HUD in JavaScript

```js
Eclipse.events.on("tick", tick => {
    if (tick % 5 !== 0 || !Eclipse.player.inWorld()) return;
    const pos = Eclipse.player.getPos();
    const text = [pos.x, pos.y, pos.z].map(Math.floor).join(", ");
    Eclipse.hud.text("coords", "XYZ: " + text, 0.03, 0.28);
});
Eclipse.events.on("worldLeave", () => Eclipse.render.remove("coords"));
```

### Position HUD in Lua

```lua
Eclipse.events.on("tick", function(tick)
    if tick % 5 ~= 0 or not Eclipse.player.inWorld() then return end
    local p = Eclipse.player.getPos()
    local text = string.format("XYZ: %d, %d, %d", math.floor(p.x), math.floor(p.y), math.floor(p.z))
    Eclipse.hud.text("coords", text, 0.03, 0.28)
end)
Eclipse.events.on("worldLeave", function() Eclipse.render.remove("coords") end)
```

### Position HUD in Python

```python
def draw_coords(tick):
    if tick % 5 != 0 or not Eclipse.player.inWorld():
        return
    p = Eclipse.player.getPos()
    text = "XYZ: " + str(math.floor(p["x"])) + ", " + str(math.floor(p["y"])) + ", " + str(math.floor(p["z"]))
    Eclipse.hud.text("coords", text, 0.03, 0.28)

def clear_coords():
    Eclipse.render.remove("coords")

Eclipse.events.on("tick", draw_coords)
Eclipse.events.on("worldLeave", clear_coords)
```

## 6. Reading game state and configuring mods

| API | Usage |
|---|---|
| `Eclipse.getVersion()` | Current MCPE version, not launcher version. |
| `Eclipse.apiVersion` / `Eclipse.getApiVersion()` | Numerical script API level. |
| `Eclipse.getTicks()`, `Eclipse.getFps()` | Host tick counter and measured FPS. |
| `Eclipse.player.getPos()` | Data object with x, y, z. |
| `Eclipse.player.getX/Y/Z()`, `getPitch()`, `getYaw()` | Player coordinates and angles. |
| `Eclipse.player.inWorld()` | Whether there is an active world. |
| `Eclipse.player.getHealth()`, `getMaxHealth()` | Player health. |
| `Eclipse.world.getTile(x,y,z)`, `getData(x,y,z)` | Block ID and metadata. |
| `Eclipse.game.isMultiplayer()`, `getServerInfo()` | Current session information. |
| `Eclipse.getOption(key, fallback)`, `getOptionBool(key, fallback)` | Read text/boolean preferences. |
| `Eclipse.options.getNumber(key, fallback)` | Read a numeric preference. |
| `Eclipse.settings.addToggle(key,title,default,category?)` | Register a toggle. |
| `Eclipse.settings.addSlider(key,title,min,max,step,default,category?)` | Register a slider. |
| `Eclipse.settings.addChoice(key,title,choices,default,category?)` | Register a list of choices. |
| `Eclipse.settings.addText(key,title,default,category?)` | Register a text option. |
| `Eclipse.storage.get(key, fallback)`, `set(key,value)` | Persist text values per mod. |
| `Eclipse.storage.has(key)`, `keys()`, `remove(key)`, `clear()` | Manage mod storage. In API 3, legacy has/keys may not reflect values written via set; prefer get with a fallback. |
| `Eclipse.log(message)` | Write to the diagnostic log. |

Register dynamic settings once. Bundle authors can instead declare options
in the manifest. Save persistent data on changes, not every tick. Never
store credentials in mod storage.

Example of option registration and change handling (JS):

```js
Eclipse.settings.addSlider("scale", "HUD scale", 1, 3, 0.1, 2);
Eclipse.settings.onChange((key, value) => {
    if (key === "scale") Eclipse.log("Scale: " + value);
});
```

## 7. Commands, shortcuts and timers

`Eclipse.commands.register(name, description, callback)` returns whether
registration succeeds. The shorter `register(name, callback)` form is
supported. Commands begin with a dot in chat; list registered commands
with `.help`. Dot commands are handled locally, clear the chat input and
are not sent to a multiplayer server. They also work in multiplayer
visual/info mode, subject to restrictions on gameplay-changing API methods.
The callback receives the array/list of arguments and the
raw command without the leading dot. Arguments are whitespace-separated,
not shell-style quoted arguments. To display a private response, use
`Eclipse.ui.showChat(message)`; use `Eclipse.player.inWorld()` before
requesting coordinates or health. Use `commands.unregister(name)` and
`commands.list()` for management.

```python
def my_position(args, raw):
    if Eclipse.player.inWorld():
        pos = Eclipse.player.getPos()
        Eclipse.ui.showChat("X: " + str(pos["x"]))

Eclipse.commands.register("mypos", "Show your position", my_position)
```

Input shortcuts are configured by the player in **Keys**. Registering
`keybind` makes an enabled mod handle its shortcut instead of toggling
its enabled state. Phase is "down" or "up"; codes are Android key codes or
-1 (left mouse), -2 (right), -3 (middle), -6 (forward). Repeated key-down
events are ignored. Treat only "down" for toggle actions.

```lua
Eclipse.events.on("keybind", function(phase, code)
    if phase == "down" then
        Eclipse.ui.showTip("Shortcut pressed")
    end
end)
```

Timers run on the host tick. The delay is approximate, not a separate
thread:

- `Eclipse.timer.setTimeout(callback, delayMs)`: one-shot timer, returns ID.
- `Eclipse.timer.setInterval(callback, intervalMs)`: repeating timer.
- `Eclipse.timer.clearTimeout(id)` / `clearInterval(id)`: cancellation.
- `Eclipse.timer.ticks()`: host ticks.

```js
const timer = Eclipse.timer.setInterval(() => {
    if (Eclipse.player.inWorld()) Eclipse.log("FPS: " + Eclipse.getFps());
}, 5000);
Eclipse.events.on("unload", () => Eclipse.timer.clearInterval(timer));
```

## 8. Specialized namespaces and examples

| Namespace | Purpose |
|---|---|
| `player`, `entity`, `mobs`, `world`, `inventory`, `raycast` | Game information and permitted local gameplay operations. |
| `hud`, `render`, `render3d`, `ui`, `screen` | Screen elements, 3D geometry and interface. |
| `crosshair`, `touchCircle`, `touch` | Crosshair, touch indicator and widgets. |
| `model`, `anim`, `hand`, `camera`, `cinema`, `uiAnim` | Visual transforms, animation, camera. |
| `sky`, `shader`, `texture`, `particles`, `waypoints` | Visual resources and markers. |
| `settings`, `options`, `storage`, `commands`, `events`, `timer` | Settings, data and lifecycle. |
| `game`, `info`, `device`, `debug`, `time`, `math`, `vec3`, `color` | Game utilities, information and math. |
| `registry`, `customEntity` | Local custom content; not modern native Bedrock registries. |
| `bus` | Inter-mod messaging. |
| `chat`, `net`, `http`, `packets` | Communication information and runtime-restricted operations. HTTP emits response/error events. |
| `audio` | Existing audio resource playback. |
| `api` | Runtime public method introspection. |

Use the [binding reference](api-reference.md) to look up methods, their
arguments, return values, descriptions and compatibility notes.

**Local marker with structured data:** script options are editable by the
player; use the same API values regardless of script language.

```lua
local options = {x=0.02, y=0.25}
Eclipse.hud.text("marker", "Home", options.x, options.y, "#FF80D8FF", 1.5)
```

**Discover a namespace:** `Eclipse.api.list(namespace?)` returns the actual
public Eclipse method names, without the Eclipse prefix. It does not list
ModPE globals, constants or internal bindings.
`Eclipse.api.docs(namespace?)` returns English Markdown with declared
unified-registry signatures and the full matching method-name index.
`Eclipse.api.version()` returns the API version.

```python
for method in Eclipse.api.list("hud"):
    Eclipse.log(method)
```

Camel-case names are the public contract. The existing snake_case aliases
of the unified registry are also available in all three languages.

## 9. Migration, testing and performance

- API 3 standardizes behavior across the supported languages. Test older
  API 2 mods that rely on language-specific return values or undocumented
  behavior. Use true boolean event flags instead of
  comparing strings, and check data object shapes.
- Test both MCPE versions, ARM32 and ARM64. Exercise load, join, leave,
  pause, option changes, key down/up and disabling the mod.
- Avoid blocking loops, repeated file/HTTP operations and large data
  conversions during each tick. Update informational HUDs every 4–10
  ticks when appropriate. Cache data and use event-driven work.
- Use the safe mode and diagnostic log to isolate game compatibility issues. Include the MCPE version, ABI, launcher build and reproduction
  steps in reports.
- Scripts must respect normal multiplayer and integrity restrictions.
  Do not distribute third-party APKs, libraries or assets without permission.

## 10. Troubleshooting

| Symptom | What to check |
|---|---|
| The mod does not appear | Check the file extension, UTF-8 encoding and bundle manifest paths. |
| The mod appears but does nothing | Enable it, verify its declared API and MCPE version, and check the diagnostic log. |
| The HUD is invisible | Join a world, check the screen filter, position, color alpha, and whether the option controlling visibility is enabled. |
| A callback never runs | Register it at load time and use the exact case of the documented event name. |
| A preference resets | Preserve the option key and write persistent choices only when changed. |
| A method works offline but not online | Multiplayer permissions may restrict the operation. Do not attempt to bypass them. |
| An example fails in one language | Check syntax support and the differences in array indexing, booleans and object access. |

Test third-party mods in a local test world before distributing them.
The examples describe public API usage, not launcher implementation.
