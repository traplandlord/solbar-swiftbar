# SOLbar — Solana price for SwiftBar

A tiny SwiftBar/BitBar plugin that shows **Solana (SOL)** price and **24h change** in your macOS menu bar.

Author: **traplordvee626** — <traplordvee626@gmail.com>

## One-liner install (after you publish to GitHub)

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/traplordvee626/solbar-swiftbar/main/install.sh)"
```

The script creates `~/SwiftBarPlugins`, downloads `solbar.1m.py`, makes it executable, and prompts users to set SwiftBar → Preferences → Plugins Directory → `~/SwiftBarPlugins`.

## Manual install

```bash
mkdir -p "$HOME/SwiftBarPlugins"
cp solbar.1m.py "$HOME/SwiftBarPlugins/"
chmod +x "$HOME/SwiftBarPlugins/solbar.1m.py"
open -a "SwiftBar" || true
```

Then in **SwiftBar → Preferences → Plugins Directory**, set to:
```
~/SwiftBarPlugins
```

## Customize
- **Refresh rate**: rename to `solbar.30s.py` or `solbar.5m.py`
- **Currency**: change `vs_currencies=usd` in the script
- **Color**: tweak the `color=` line

## Support
Issues/feature requests: https://github.com/traplordvee626/solbar-swiftbar/issues  
Contact: traplordvee626@gmail.com

## License
MIT — see [LICENSE](LICENSE).
