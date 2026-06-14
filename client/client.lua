local task_distrub = require("task_distrub")
local url = "http://127.0.0.1:8000/ask"

local function handle_question(question)
    local requestData = {
        player = "Steve",
        question = question,
        position = { x = 100, y = 64, z = 200 }
    }

    local jsonString = textutils.serializeJSON(requestData)
    local headers = {
        ["Content-Type"] = "application/json"
    }

    local response, err = http.post(url, jsonString, headers)

    if response then
        local statusCode, statusMsg = response.getResponseCode()
        if statusCode == 200 then
            local responseJson = response.readAll()
            local responseData = textutils.unserialiseJSON(responseJson)
            
            print("AI reply: " .. responseData.chat .. "\n")

            if responseData.actions and #responseData.actions ~= 0 then
                execute_actions(responseData.actions)
                
            end
        else
            print("server reply error: " .. statusCode .. " " .. statusMsg)
        end
        response.close()
    else
        print("request failed: " .. err)
    end
end

-- 主循环
while true do
    print("what you want to chat? ('quit' to exit)")
    local question = io.read()
    
    if question == "quit" then
        break
    end
    
    if question and question ~= "" then
        handle_question(question)
    end
    
    sleep(0.5) -- 避免CPU占用过高
end