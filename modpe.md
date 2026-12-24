# ModPE compatibility in Eclipse

API 3 exposes the same public ModPE/BlockLauncher compatibility bindings
in Lua, JavaScript and Python. This is not a complete implementation of
BlockLauncher or the modern Minecraft Bedrock Script API. Its
[shared reference](api-reference.md) identifies the implemented bindings.

## Legacy globals

| Global | Representative methods |
|---|---|
| `ModPE` | `getMinecraftVersion()`, `showTipMessage(text)`, `saveData(key,value)`, `readData(key)`, `removeData(key)` |
| `Player` | `getX/Y/Z()`, `getEntity()`, `getHealth()`, `getCarriedItem()`, `getSelectedSlotId()` |
| `Level` | `getTile(x,y,z)`, `getData(x,y,z)`, `getTime()`, `getGameMode()` |
| `Entity` | `getX/Y/Z(entityId)`, `getHealth(entityId)`, `getEntityTypeId(entityId)`, `getAll()` |
| `Item` | `getName(id,damage,...)`, `getMaxDamage(id)`, `getMaxStackSize(id)` |
| `Block` | Legacy block data, properties and definition helpers. |
| `Server` | Available connection/player queries. |
| Global helpers | `clientMessage(text)`, `getTile(x,y,z)`, `setTile(x,y,z,id,data)`, `getPlayerX/Y/Z()` |

Some bindings are compatibility stubs, not full original implementations.
For example `preventDefault()`, `ModPE.dumpVtable()`,
`ModPE.overrideTexture()` and `Server.joinServer()` are no-ops.
Legacy item/block registration can store compatibility metadata without
creating a new native item/block class. Android-specific UI code is not portable across languages. Prefer the modern Eclipse namespace.

## Choosing a migration approach

For a new mod, prefer the modern Eclipse API. If you are porting an existing
script, keep legacy names for supported queries until the mod runs, then
replace them gradually. For example, the local X coordinate can be read using
`Player.getX()` or `Eclipse.player.getX()`; both are simple public queries.
Do not assume that a legacy API can create custom native content or cancel
game events merely because the method name is recognized.

## Legacy callbacks

The following aliases are recognized in all three languages. The first
defined alias in a row is used. Global callbacks and modern event
listeners can both run; avoid registering the same logic twice.

| Event | Global aliases |
|---|---|
| load | onLoad, on_load |
| tick | modTick, onTick, on_tick |
| worldJoin | newLevel, onWorldJoin, on_world_join |
| worldLeave | leaveGame, onWorldLeave, on_world_leave |
| attack | attackHook, onAttack, on_attack |
| destroyBlock | destroyBlock, onDestroyBlock, on_destroy_block |
| startDestroyBlock | startDestroyBlock, onStartDestroyBlock, on_start_destroy_block |
| screenChange | onScreenChange, screenChangeHook, on_screen_change |
| chat | chatHook, onChat, on_chat |
| useItem | useItem, onUseItem, on_use_item |
| entityHurt | entityHurtHook, onEntityHurt, on_entity_hurt |
| death | deathHook, onDeath, on_death |
| local command | procCmd, proc_cmd |

The tick counter is passed even to legacy tick callbacks. The
[developer guide](README.md#4-lifecycle-and-events) lists event argument
order. Legacy callbacks are queued notifications; returning false does
not cancel an already-processed action. A command callback receives the
raw command text without the leading dot.

### JavaScript

```js
// @name ModPE World Info
// @minApi 3
// @versions 0.14.3, 0.15.10
function newLevel() {
    clientMessage("MCPE " + ModPE.getMinecraftVersion());
}
function modTick(tick) {
    if (tick % 20 !== 0 || !Eclipse.player.inWorld()) return;
    Eclipse.hud.text("legacy_x", "X: " + Math.floor(Player.getX()), 0.04, 0.32);
}
function leaveGame() {
    Eclipse.render.remove("legacy_x");
}
```

### Lua

```lua
function newLevel()
    clientMessage("MCPE " .. ModPE.getMinecraftVersion())
end
function modTick(tick)
    if tick % 20 ~= 0 or not Eclipse.player.inWorld() then return end
    Eclipse.hud.text("legacy_x", "X: " .. math.floor(Player.getX()), 0.04, 0.32)
end
function leaveGame()
    Eclipse.render.remove("legacy_x")
end
```

### Python

```python
def newLevel():
    clientMessage("MCPE " + ModPE.getMinecraftVersion())

def modTick(tick):
    if tick % 20 != 0 or not Eclipse.player.inWorld():
        return
    Eclipse.hud.text("legacy_x", "X: " + str(math.floor(Player.getX())), 0.04, 0.32)

def leaveGame():
    Eclipse.render.remove("legacy_x")
```

## Constants and migration

The public legacy constant tables provide identifiers for old MCPE entity IDs, effects, block faces, particles,
items and enchantments. Access them as `BlockFace.UP`, `EntityType.ZOMBIE`
or `Eclipse.constants.BlockFace.UP` in all three languages. Do not use
modern Bedrock IDs interchangeably. See the
[constant tables](api-reference.md#modpe-constants).

When migrating a script:

1. Preserve game-independent logic and replace Android UI code with
   `Eclipse.hud`, `Eclipse.render` and `Eclipse.ui`.
2. Prefer `Eclipse.events.on`, `Eclipse.commands`, `Eclipse.options`
   and `Eclipse.storage` for callbacks, commands, settings and data.
3. Test actual game compatibility on both game versions and architectures.
   Read-only/visual multiplayer policy applies regardless of language.
4. Do not modify or repackage Minecraft to import a mod.
