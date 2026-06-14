local config = {}

-- CC电脑对应红石端口方向与对应的移动自由度轴（根据实际机器方向调整）
config.DIRECTIONS = {
    X = "right",
    Z = "left", 
    Reverse = "back",
    grab = "front",
    Y = "top",
    TBD = "bottom"
    --左侧X方向离合器，右侧Z方向离合器，背侧所有轴反转齿轮箱，顶部升降绳索滑轮离合器
    --TBD 为待定
    --底部用于连接显示屏，目前被占用

}

-- 默认速度参数
config.DEFAULT_RFP = 64

-- 移动速度系数
config.MOVE_SPEED_COEFFICIENT = 25.6

config.START_POS = {x = -36, y = 90, z = 28}

-- -- 电机控制引脚名称
-- config.PIN_NAMES = {
--     MOTOR_X = "left",
--     MOTOR_Y = "top", 
--     MOTOR_Z = "right"
-- }

return config