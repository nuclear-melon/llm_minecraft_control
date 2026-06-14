local config = require("config")
local relayCtrl = require("relaycontrol")

local controller = {}

function controller.move_with_debug(delat_position,rfp,decr)
    local t=(delat_position*config.MOVE_SPEED_COEFFICIENT)/rfp

    local monitor=peripheral.find("monitor")
    monitor.write(string.format("%s controller is moving",decr))
    local x,y=monitor.getCursorPos()
    monitor.setCursorPos(1,y+1)

    redstone.setOutput(string.format("%s",decr),true)
    sleep(t)
    redstone.setOutput(decr,false)

    monitor.write(string.format("%s action over",decr))
    x,y=monitor.getCursorPos()
    monitor.setCursorPos(1,y+1)

end



function controller.move(delta_position,rfp,decr)
    local is_reverse=false
    if (decr == config.DIRECTIONS.X or decr == config.DIRECTIONS.Z) and delta_position < 0 then
        is_reverse=true
    elseif decr == config.DIRECTIONS.Y and delta_position > 0 then
        is_reverse=true
    end

    if is_reverse == true then
        relayCtrl.on(config.DIRECTIONS.Reverse)
    end

    local t=((math.abs(delta_position)+0.4)*config.MOVE_SPEED_COEFFICIENT)/rfp
    relayCtrl.on(string.format("%s",decr))
    sleep(t)
    relayCtrl.off(decr)

    if is_reverse == true then
        relayCtrl.off(config.DIRECTIONS.Reverse)
    end
end

function controller.grab(delta_y,rfp)
    controller.move(delta_y,rfp,config.DIRECTIONS.Y)
    sleep(0.1)
    relayCtrl.on(config.DIRECTIONS.grab)
    sleep(0.1)
    relayCtrl.off(config.DIRECTIONS.grab)
    sleep(0.1)
    controller.move(-delta_y,rfp,config.DIRECTIONS.Y)
end

function controller.move_2d(delat_x,delat_z,rfp)
    controller.move(delat_x,rfp,config.DIRECTIONS.X)
    controller.move(delat_z,rfp,config.DIRECTIONS.Z)
end



function controller.move_and_return(delat_x,delat_y,delat_z,rfp)
    local monitor=peripheral.find("monitor")
    monitor.clear()
    monitor.setCursorPos(1,1)


    controller.move_2d(delat_x,delat_z,rfp)
    controller.grab(delat_y,rfp)

    monitor.write("miner has moved,now it will be return")
    x,y=monitor.getCursorPos()
    monitor.setCursorPos(1,y+1)


    controller.move_2d(-delat_x,-delat_z,rfp)
    monitor.write("the task has been finished")

end


function controller.place(src_pos, target_pos,now_pos,rpm)
    dx1,dy1,dz1=(src_pos.x-now_pos.x),(src_pos.y-now_pos.y),(src_pos.z-now_pos.z)
    dx2,dy2,dz2=(target_pos.x-src_pos.x),(target_pos.y-now_pos.y),(target_pos.z-src_pos.z)
    controller.move_2d(dx1,dz1,rpm)
    controller.grab(dy1,rpm)
    controller.move_2d(dx2,dz2,rpm)
    controller.grab(dy2,rpm)
end





-- 读取坐标输入
function controller.read_coord(prompt)
    print(prompt)
    local input = read()
    
    -- 输入为空则返回 nil
    if not input or input == "" then
        return nil
    end
    
    -- 提取所有数字（支持负数和小数）
    local nums = {}
    for num in string.gmatch(input, "[-]?[%d]+[.]?[%d]*") do
        table.insert(nums, tonumber(num))
    end
    
    -- 需要至少3个数字
    if #nums < 3 then
        print("错误: 需要输入 X, Y, Z 三个坐标")
        return read_coord(prompt)  -- 递归重新输入
    end
    
    -- 返回坐标表
    return {x = nums[1], y = nums[2], z = nums[3]}
end

return controller
