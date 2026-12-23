# MCP sunucusu ekleme komutları (Bölüm 9)

```bash
# Uzak (HTTP) sunucu
claude mcp add --transport http <ad> <url>

# Yerel (stdio) sunucu
claude mcp add --transport stdio <ad> \
  -- <komut> [argümanlar]

# Yönetim
claude mcp list
claude mcp get <ad>
claude mcp remove <ad>
```

> Komutlar sürümle değişebilir; güncel söz dizimi için Claude Code belgelerine bakın. Güvenmediğiniz bir MCP sunucusunu eklemeyin ve yetkileri en dar tutun.
