-- relayLib.lua
-- 自动查找网络中的第一个红石中继器并返回控制接口

local function findRelay()
    -- peripheral.find 会在所有已连接的外设中查找类型为 "redstone_relay" 的设备
    local relay = peripheral.find("redstone_relay")
    if not relay then
        error("no redstone_relay", 2)
    end
    return relay
end

-- 返回操作函数，用法与官方 redstone API 完全一致
return {
    get = findRelay,            -- 获取中继器对象
    on = function(side)         -- 开启某个面的信号
        local r = findRelay()
        r.setOutput(side, true)
    end,
    off = function(side)        -- 关闭某个面的信号
        local r = findRelay()
        r.setOutput(side, false)
    end,
    getOutput = function(side)   -- 查询当前输出状态
        local r = findRelay()
        return r.getOutput(side)
    end
}