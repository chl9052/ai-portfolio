# M1 会话协议定稿

## 1. 事件字段 (Event Fields)
- `event_id`: 唯一事件标识
- `session_id`: 会话唯一标识
- `type`: 事件类型（如 user_message, agent_response, tool_call, error）
- `payload`: 具体数据体（JSON格式）

## 2. 状态机 (State Machine)
- 状态流转：初始化(INIT) -> 思考中(THINKING) -> 调用工具(TOOL_CALLING) -> 生成中(GENERATING) -> 完成(DONE)。支持中途打断回退。

## 3. 权威幂等 (Authoritative Idempotency)
- 客户端发送消息时携带唯一的 `client_msg_id` (seq)，服务端需记录已处理的 ID。若因网络重试收到重复 ID，直接返回上次结果，不重复执行。

## 4. 断线语义 (Disconnection Semantics)
- 若生成过程中断线，客户端应通过 `session_id` 发起重连。服务端支持断点续传，或返回最后完整生成的 `event_id` 供客户端恢复。
