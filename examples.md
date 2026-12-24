# Worked examples

These examples are standalone, original demonstration mods. They use public
API calls only: no launcher source code or third-party code is necessary.

## 1. Run an example

1. Choose one language and create a UTF-8 text file with its extension:
   `.lua`, `.js`, or `.py`.
2. Copy the complete script for that language below.
3. Import it from **Mods**, enable it, and join a local world.
4. Open the mod's configuration to change the label or visibility.
5. Set a shortcut in **Keys**, or enter the example's dot command in chat.

## 2. Build an FPS HUD

This mod reads measured FPS and displays it on screen. It uses a persistent
visibility preference and a separate user-editable option. A shortcut or
command toggles the visibility preference; the Show HUD setting can
independently prevent drawing.

### How the example works

| Step | Public API | Why it is used |
|---|---|---|
| Read a saved preference | `Eclipse.storage.get` | Restore the user's last visibility choice; default to visible. |
| Observe ticks | `Eclipse.events.on("tick", callback)` | Refresh the counter every five ticks, rather than on every rendered frame. |
| Check the world and preferences | `Eclipse.player.inWorld`, `Eclipse.getOptionBool` | Do not draw in menus or when the option is disabled. |
| Read and display FPS | `Eclipse.getFps`, `Eclipse.hud.text` | Display a rounded-down value at a normalized position. The stable ID updates the same element. |
| Handle input | `Eclipse.events.on("keybind", callback)` | Toggle on key-down only, avoiding a second toggle when the key is released. |
| Register a command | `Eclipse.commands.register` | Expose the same toggle through a local chat command. |
| Save a change | `Eclipse.storage.set` | Persist only when the user changes the preference. |
| Clean up | `Eclipse.render.remove` | Remove the text when hidden, leaving the world, or unloading. |

Enable only one language implementation at a time, since the three
examples draw at the same screen position.

### Lua

Save as `fps-hud.lua`. Local command: `.luafps`.

```lua
-- @name FPS HUD (Lua)
-- @author Eclipse
-- @version 1.0
-- @description HUD, settings, command and keybind example.
-- @versions 0.14.3, 0.15.10
-- @minApi 3
-- @category HUD
-- @option text|label|Label|FPS
-- @option boolean|showHud|Show HUD|true

local visible = Eclipse.storage.get("visible", "true") == "true"

local function hide()
    Eclipse.render.remove("fps")
end

local function toggle()
    visible = not visible
    Eclipse.storage.set("visible", visible and "true" or "false")
    if not visible then hide() end
end

Eclipse.events.on("tick", function(tick)
    if tick % 5 ~= 0 then return end
    if visible and Eclipse.player.inWorld() and Eclipse.getOptionBool("showHud", true) then
        Eclipse.hud.text("fps", Eclipse.getOption("label", "FPS") .. ": " .. tostring(math.floor(Eclipse.getFps())), 0.03, 0.2, "#FFFFFFFF", 2)
    else
        hide()
    end
end)

Eclipse.events.on("keybind", function(phase, code)
    if phase == "down" then toggle() end
end)

Eclipse.events.on("worldLeave", hide)
Eclipse.events.on("unload", hide)
Eclipse.commands.register("luafps", "Toggle the HUD Lua", function(args, raw)
    toggle()
end)
```

### JavaScript (ES6)

Save as `fps-hud.js`. Local command: `.jsfps`.

```js
// @name FPS HUD (JavaScript)
// @author Eclipse
// @version 1.0
// @description HUD, settings, command and keybind example.
// @versions 0.14.3, 0.15.10
// @minApi 3
// @category HUD
// @option text|label|Label|FPS
// @option boolean|showHud|Show HUD|true

let visible = Eclipse.storage.get("visible", "true") === "true";
const hide = () => Eclipse.render.remove("fps");

const toggle = () => {
    visible = !visible;
    Eclipse.storage.set("visible", visible ? "true" : "false");
    if (!visible) hide();
};

Eclipse.events.on("tick", (tick) => {
    if (tick % 5 !== 0) return;
    if (visible && Eclipse.player.inWorld() && Eclipse.getOptionBool("showHud", true)) {
        const label = Eclipse.getOption("label", "FPS");
        Eclipse.hud.text("fps", label + ": " + Math.floor(Eclipse.getFps()), 0.03, 0.2, "#FFFFFFFF", 2);
    } else {
        hide();
    }
});

Eclipse.events.on("keybind", (phase, code) => {
    if (phase === "down") toggle();
});
Eclipse.events.on("worldLeave", hide);
Eclipse.events.on("unload", hide);
Eclipse.commands.register("jsfps", "Toggle the HUD JS", (args, raw) => toggle());
```

### Python

Save as `fps-hud.py`. Local command: `.pyfps`.

```python
# @name FPS HUD (Python)
# @author Eclipse
# @version 1.0
# @description HUD, settings, command and keybind example.
# @versions 0.14.3, 0.15.10
# @minApi 3
# @category HUD
# @option text|label|Label|FPS
# @option boolean|showHud|Show HUD|true

visible = Eclipse.storage.get("visible", "true") == "true"

def hide():
    Eclipse.render.remove("fps")

def toggle():
    global visible
    visible = not visible
    if visible:
        Eclipse.storage.set("visible", "true")
    else:
        Eclipse.storage.set("visible", "false")
        hide()

def on_tick(tick):
    if tick % 5 != 0:
        return
    if visible and Eclipse.player.inWorld() and Eclipse.getOptionBool("showHud", True):
        label = Eclipse.getOption("label", "FPS")
        Eclipse.hud.text("fps", label + ": " + str(int(Eclipse.getFps())), 0.03, 0.2, "#FFFFFFFF", 2)
    else:
        hide()

def on_key(phase, code):
    if phase == "down":
        toggle()

def on_command(args, raw):
    toggle()

Eclipse.events.on("tick", on_tick)
Eclipse.events.on("keybind", on_key)
Eclipse.events.on("worldLeave", hide)
Eclipse.events.on("unload", hide)
Eclipse.commands.register("pyfps", "Toggle the HUD Python", on_command)
```

## 3. Package a mod bundle

A bundle is a ZIP archive with a manifest at its root. Put the script you
selected in the same directory as the manifest. For example, for Lua:

```text
manifest.json
fps-hud.lua
```

Create a manifest using the public bundle format:

```json
{
  "id": "example_fps_bundle",
  "name": "Example FPS Bundle",
  "version": "1.0",
  "minApiVersion": 3,
  "mods": [
    {
      "id": "example_fps_lua",
      "name": "FPS HUD",
      "type": "lua",
      "script": "fps-hud.lua",
      "supportedVersions": ["0.14.3", "0.15.10"],
      "options": [
        {"key": "label", "title": "Label", "type": "text", "default": "FPS"},
        {"key": "showHud", "title": "Show HUD", "type": "boolean", "default": "true"}
      ]
    }
  ]
}
```

For a JavaScript or Python bundle, change the script filename and type to
match the selected language. Use `js` or `python` as the type. Keep IDs
unique for your own published mods and stable across subsequent versions.

## 4. What to try next

- Move the HUD: replace the X and Y parameters with different values between
  zero and one.
- Change its color: try `#FF80D8FF` for opaque light blue.
- Adjust the refresh rate: five ticks is roughly a quarter of a second
  at 20 ticks per second. Increase the interval if you need less frequent updates.
- Add a slider for HUD scale using `Eclipse.settings.addSlider`, then read
  its effective value using `Eclipse.options.getNumber`.
- Test the script in both game versions and verify that its drawing disappears
  after leaving the world or disabling the mod.

See the [developer guide](README.md) and [API reference](api-reference.md)
for the full public method index.
