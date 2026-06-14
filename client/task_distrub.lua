local control = require("control")
local config = require("config")
local light = require("RedstoneLib")


local command_map = {
    move_2d = function(params) return control.move_2d(params.x,  params.z, params.rfp) end,
    place = function(params) return control.place(params.src_pos, params.target_pos, params.now_pos, config.DEFAULT_RFP) end,
    move = function(params) return control.move(params.delta_position,params.rfp,params.decr) end,
    lightcontrol = function(params) return light.lightcontrol(params.light_switch, params.light_position) end,

}




function execute_command(cmd, params)
    local func = command_map[cmd]
    if func then
        return func(params)
    end
    return {error = "Unknown command"}
end


function execute_actions(actions)
    local results = {}
    
    for i, action in ipairs(actions) do
        local cmd = action.command
        local params = action.params or {}
        
        local func = command_map[cmd]
        if func then
            local result = func(params)
            table.insert(results, {index = i, command = cmd, result = result})
        else
            table.insert(results, {index = i, command = cmd, error = "Unknown command"})
        end
    end
    
    return results
end

return {
    execute_command = execute_command,
    execute_actions = execute_actions
}

-- execute_command("move_to", {x = 10, y = 20, z = 30, rfp = 64})
