local config = require("config")
local relayCtrl = require("relaycontrol")
local controller = require("control")


local pos_reset = true

if pos_reset then
    controller.move(10,config.DEFAULT_RFP,config.DIRECTIONS.Y)
    controller.move(-15,config.DEFAULT_RFP,config.DIRECTIONS.X)
    controller.move(-15,config.DEFAULT_RFP,config.DIRECTIONS.Z)
end




relayCtrl.off("left")
relayCtrl.off("right")
relayCtrl.off("top")
relayCtrl.off("bottom")
relayCtrl.off("front")
relayCtrl.off("back")
print("all off")