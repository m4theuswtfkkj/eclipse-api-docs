# Advanced API concepts

This chapter complements the [API reference](api-reference.md). All examples
are independent mod scripts; they do not require any private launcher code.

## Data objects and optional parameters

Use a language's ordinary object or dictionary type for named fields and an
array or list for ordered entries. A Lua table with consecutive numeric
indices is an array; a table with named keys is an object. An empty table
is treated as an object, not an empty array.

When a method accepts both an options object and positional parameters,
prefer the object for clarity. Omit trailing optional parameters rather
than passing an arbitrary placeholder. Read the method's description
before assuming an omitted argument uses the same default as another
method.

## Rendering and interactive widgets

Give resources unique IDs, especially widgets and textures. Reusing an ID
can update an existing resource rather than creating another. Use screen
coordinates from 0 to 1, where the origin is at the top left. Small
fractional widths and heights make widgets responsive to resolution.

A rendering layer controls draw order; it does not grant input focus.
A touch widget receives its interactions through widget events. For
example, the following mod creates a button to show a local tip and
removes the widget when leaving the world.

### Lua

```lua
local id = "example.notice"

Eclipse.events.on("worldJoin", function()
    Eclipse.touch.addButton(id, "Info", 0.75, 0.30, 0.15, 0.08,
        {bgColor = "#CC1E293B", textColor = "#FFFFFFFF"})
end)
Eclipse.events.on("widgetTap", function(widgetId)
    if widgetId == id then Eclipse.ui.showTip("Hello from your mod!") end
end)
local function cleanup()
    Eclipse.touch.remove(id)
end
Eclipse.events.on("worldLeave", cleanup)
Eclipse.events.on("unload", cleanup)
```

### JavaScript (ES6)

```js
const widget = "example.notice";
Eclipse.events.on("worldJoin", () => {
    Eclipse.touch.addButton(widget, "Info", 0.75, 0.30, 0.15, 0.08,
        {bgColor: "#CC1E293B", textColor: "#FFFFFFFF"});
});
Eclipse.events.on("widgetTap", id => {
    if (id === widget) Eclipse.ui.showTip("Hello from your mod!");
});
const cleanup = () => Eclipse.touch.remove(widget);
Eclipse.events.on("worldLeave", cleanup);
Eclipse.events.on("unload", cleanup);
```

### Python

```python
widget = "example.notice"

def create_button():
    Eclipse.touch.addButton(widget, "Info", 0.75, 0.30, 0.15, 0.08,
        {"bgColor": "#CC1E293B", "textColor": "#FFFFFFFF"})

def on_tap(widget_id):
    if widget_id == widget:
        Eclipse.ui.showTip("Hello from your mod!")

def cleanup():
    Eclipse.touch.remove(widget)

Eclipse.events.on("worldJoin", create_button)
Eclipse.events.on("widgetTap", on_tap)
Eclipse.events.on("worldLeave", cleanup)
Eclipse.events.on("unload", cleanup)
```

## Custom content and recipes

The custom content API is based on existing game items, blocks and mobs.
It is not the modern Bedrock behavior-pack system. Definitions are
registered during the script lifecycle; check the boolean return value
and give each definition a stable, unique string ID.

- An item definition uses a base item ID and optional auxiliary data.
  Optional effect and heal fields configure its supported local behavior.
- A block definition uses a base block ID and data. Glow and label fields
  customize its presentation. Tracked custom blocks are not new native
  block classes.
- An entity definition uses an existing mob type as its base, optionally
  with scale, name, health, model animation and other supported properties.
- Recipes identify existing item IDs, a result stack, and a list of
  ingredient objects. Each ingredient accepts id, count and aux; an aux
  value of -1 matches any variant. Register recipes before querying or
  invoking them in an authorized local world.

For example, register a small local test recipe for converting two
planks into four sticks. The example uses numeric legacy item IDs.

### Lua

```lua
local registered = Eclipse.registry.addRecipe(
    "example.sticks", 280, 4, 0, {{id=5, count=2, aux=0}})
```

### JavaScript (ES6)

```js
const registered = Eclipse.registry.addRecipe(
    "example.sticks", 280, 4, 0, [{id: 5, count: 2, aux: 0}]);
```

### Python

```python
registered = Eclipse.registry.addRecipe(
    "example.sticks", 280, 4, 0, [{"id": 5, "count": 2, "aux": 0}])
```

The returned boolean indicates registration, not whether the player
currently has the ingredients. Check canCraft separately. The numeric IDs
refer to legacy MCPE items, not modern Bedrock string identifiers.

## Asynchronous communication

HTTP operations return immediately. Subscribe to httpResponse and httpError
before requesting a resource, use distinct request IDs, and inspect the
status or error information before using the returned body. Only make
requests allowed by the launcher; never include player secrets or other
private information in requests.

Custom packet methods are advanced, runtime-restricted communication tools.
A matching server or test peer must support the same protocol. Register
custom IDs, check permission and success, release registrations on unload,
and do not interfere with normal game traffic. The packet reader and
writer support bytes, booleans, 16-bit and 32-bit integers, floats and
strings. Multi-byte numerical values use big-endian order; short reads
can return fallback values, so check remaining before reading.

For messaging between local mods, prefer Eclipse.bus. Use namespaced
channels and exchange text data. Avoid frequent per-tick network or bus
traffic.

## Compatibility and cleanup

A return value of true frequently means that a request was accepted, not
that the native game operation has completed. A fixed value or recorded
metadata in the legacy API is not proof of actual game state. Prefer modern
read methods if available and verify native results on the target version.

Some global reset operations affect other mods. Remove your own drawing,
widget or registration by ID whenever possible. Restore game preferences
only if your script changed them, and avoid overriding another mod's
configuration. Use small particle counts and moderate animation refresh
rates; disable expensive effects on low-performance devices.

Back to the [developer guide](README.md) or [API reference](api-reference.md).
