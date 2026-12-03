# Renpy HHG (iOS)

iOS source code for **Renpy HHG**, based on **Ren'Py 8.4.1**.

## Notice & Maintenance

- **Renpy HHG** will be **delisted from the Apple App Store at the end of December 2026**, as I am busy with other projects and no longer have time to maintain it.
- You are free to **take this source code and publish it directly to the Apple App Store** yourself.
- I hope it continues as a **non-profit, community/public-welfare project with no ads**.
- **Translation API Note**: The project currently uses a free translation API. If you plan to monetize or have any commercial revenue, please **remove/disable that free translation API** or switch to **iOS's built-in system translation** instead.
- **Credits**: The translation patch is from **NaveenKrishnanC@F95zone**.
- **Code Quality Note**: I am not a professional programmer—much of the early code was handwritten and can be quite messy. You may want to use an AI coding assistant to help refactor or fix parts of it.

## Build

1. Open `1.xcodeproj` in Xcode on macOS.
2. Set your own **Team** and **Bundle Identifier** under **Signing & Capabilities**.
3. Build and run (`Cmd + R`).

## Website (`web/`)

The `web/` directory contains the Node.js server (`web/web.js`) for the Renpy HHG website (homepage, `/help` powered by `web/log/help.txt`, `/privacy`, `/terms`, and a user feedback modal).

```bash
cd web
node web.js   # listens on 127.0.0.1:8080 (or process.env.PORT)
```

## License

Released into the public domain under [The Unlicense](LICENSE) — free to use, modify, and distribute without any restrictions.
