# Proxy Rules (Clash Verge Rev + Karing)

单一域名源 `rules-source.json`，通过 `python build.py` 自动生成两套格式，**不含任何机场链接、VPS IP 或密钥**：

- `clash/ai-fixed-ip.yaml`：给 **Clash Verge Rev（Mihomo）** 的 `rule-providers` 用
- `clash/direct-extra.yaml`：给 **Clash Verge Rev（Mihomo）** 的额外直连规则用
- `singbox/ai-fixed-ip.json`：给 **Karing（sing-box 内核）** 的远程规则集用
- `singbox/direct-extra.json`：给 **Karing（sing-box 内核）** 的额外直连规则集用

## 在线同步链接

- **Karing（iPhone / iPad）**：
  - AI 固定 IP 规则集：`https://fastly.jsdelivr.net/gh/MortalEase/proxy-rules@main/singbox/ai-fixed-ip.json`
  - 额外直连规则集：`https://fastly.jsdelivr.net/gh/MortalEase/proxy-rules@main/singbox/direct-extra.json`
- **Clash Verge Rev（Windows）**：
  - AI 固定 IP 规则集：`https://fastly.jsdelivr.net/gh/MortalEase/proxy-rules@main/clash/ai-fixed-ip.yaml`
  - 额外直连规则集：`https://fastly.jsdelivr.net/gh/MortalEase/proxy-rules@main/clash/direct-extra.yaml`

## Karing（iPhone / iPad）配置步骤

1. **分流 → 分流规则 → 添加规则集（URL）**：
   - 添加上面的 `singbox/ai-fixed-ip.json`（格式选 **sing-box source / JSON**），出站指向 **`VPS-SS`**（两跳分组）。
   - 同时把 Karing 内置的 **`Google`** 分流规则出站也指向 **`VPS-SS`**。
   - （可选）添加 `singbox/direct-extra.json`，出站选 **`DIRECT`**。
2. 首页模式切为 **「规则」**，默认节点选 **`机场前跳`**，开启连接即可。

## 以后如何更新规则

1. 编辑 `rules-source.json` 增删域名；
2. 运行 `python build.py` 重新生成 `clash/` 和 `singbox/`；
3. `git commit && git push` 到 GitHub，全端点击刷新规则集即可同步。
