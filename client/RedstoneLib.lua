-- redstoneLib.lua
-- 一个负责控制红石的模块

local redstone = redstone -- 引用外部的 redstone API

-- 定义一个函数：开启指定方向的红石信号
local function turnOn(side)
    redstone.setOutput(side, true)
    print("redstone turnON, side: ".. side)
end

-- 定义一个函数：关闭指定方向的红石信号
local function turnOff(side)
    redstone.setOutput(side, false)
    print("redstone turnOFF, side:" .. side)
end

-- 定义一个函数：切换指定方向的红石信号状态
local function toggle(side)
    local currentState = redstone.getOutput(side)
    redstone.setOutput(side, not currentState)
    local newState = redstone.getOutput(side) and "turnON" or "turnOFF"
    print("redstone :" .. newState .. "direction :" .. side)
end

local function lightcontrol(state,side)
    if state == "on" then
        turnOn(side)
    elseif state == "off" then
        turnOff(side)
    end
end

-- 返回一个包含所有公共函数的表
return {
    on = turnOn,
    off = turnOff,
    toggle = toggle,
    lightcontrol = lightcontrol,
}