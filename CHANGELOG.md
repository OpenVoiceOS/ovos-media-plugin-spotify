# Changelog

## [1.0.2a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.2a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.1a3...1.0.2a1)

**Merged pull requests:**

- fix: ship the spotifyd hook in the wheel and send integer positions [\#84](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/84) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.1a3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.1a3) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.1a2...1.0.1a3)

**Merged pull requests:**

- test: pin the template release with the stop fix [\#81](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/81) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.1a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.1a2) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.1a1...1.0.1a2)

**Merged pull requests:**

- test: the natural end after a stop goes through the next play [\#78](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/78) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.1a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.1a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.0a4...1.0.1a1)

**Merged pull requests:**

- fix: report TRACK\_START when the device confirms the start [\#75](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/75) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.0a4](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.0a4) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.0a3...1.0.0a4)

**Merged pull requests:**

- test: adopt the ovoscope 1.14 conformance checks [\#72](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/72) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.0a3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.0a3) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.0a2...1.0.0a3)

**Merged pull requests:**

- test: run the ovoscope MediaBackend conformance harness [\#67](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/67) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.0a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.0a2) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/1.0.0a1...1.0.0a2)

**Merged pull requests:**

- docs: complete docs with index, configuration and events [\#61](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/61) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [1.0.0a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/1.0.0a1) (2026-11-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.12a1...1.0.0a1)

**Breaking changes:**

- feat!: port to MediaBackend v2 [\#52](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/52) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.12a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.12a1) (2026-11-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.11a1...0.2.12a1)

**Merged pull requests:**

- fix: legacy next/previous/track\_info are no-ops without a Spotify connection [\#58](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/58) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.2.11a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.11a1) (2026-11-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.10a1...0.2.11a1)

**Merged pull requests:**

- fix: legacy stop\(\) is a no-op without a Spotify connection [\#55](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/55) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: accept ovos-config 3.x [\#53](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/53) ([goldyfruit](https://github.com/goldyfruit))

## [0.2.10a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.10a1) (2026-09-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.9a1...0.2.10a1)

**Merged pull requests:**

- fix: report natural track end and honour the stop contract [\#50](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/50) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.9a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.9a1) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a8...0.2.9a1)

**Merged pull requests:**

- fix: consistent 127.0.0.1 OAuth redirect\_uri \(\#26\); stop\(\) always resets state \(\#14\) [\#48](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/48) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.8a8](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a8) (2026-08-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a7...0.2.8a8)

**Merged pull requests:**

- refactor: use the current ovos-config class names [\#44](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/44) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.8a7](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a7) (2026-07-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a6...0.2.8a7)

**Merged pull requests:**

- docs: rewrite README in Simplified Technical English [\#45](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/45) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.8a6](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a6) (2026-06-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a5...0.2.8a6)

**Merged pull requests:**

- test: end-to-end test via ovoscope OCPPlayerHarness [\#42](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/42) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.8a5](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a5) (2026-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a3...0.2.8a5)

**Merged pull requests:**

- chore: add missing shared CI workflows [\#40](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/40) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.8a3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a3) (2025-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a2...0.2.8a3)

**Merged pull requests:**

- chore\(deps\): update actions/setup-python action to v6 [\#39](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/39) ([renovate[bot]](https://github.com/apps/renovate))

## [0.2.8a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a2) (2025-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.8a1...0.2.8a2)

**Merged pull requests:**

- chore\(deps\): update dependency python to 3.14 [\#35](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/35) ([renovate[bot]](https://github.com/apps/renovate))

## [0.2.8a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.8a1) (2025-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.7...0.2.8a1)

**Merged pull requests:**

- chore: Configure Renovate [\#34](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/34) ([renovate[bot]](https://github.com/apps/renovate))

## [0.2.7](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.7) (2025-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.7a2...0.2.7)

**Merged pull requests:**

- Release 0.2.7a2 [\#33](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/33) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.7a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.7a2) (2025-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.7a1...0.2.7a2)

**Merged pull requests:**

- localhost is no longer supported by spotify, needs to be ip address [\#30](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/30) ([reklis](https://github.com/reklis))

## [0.2.7a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.7a1) (2025-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.6...0.2.7a1)

**Merged pull requests:**

- Update requirements.txt [\#31](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/31) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.6](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.6) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.6a1...0.2.6)

**Merged pull requests:**

- Release 0.2.6a1 [\#29](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/29) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.6a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.6a1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.5...0.2.6a1)

## [0.2.5](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.5) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.5a1...0.2.5)

**Merged pull requests:**

- Release 0.2.5a1 [\#28](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/28) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.5a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.5a1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.4...0.2.5a1)

**Merged pull requests:**

- fix: compatibility with ovos-plugin-manager 1.X.X [\#27](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/27) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.4](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.4) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.4a1...0.2.4)

**Merged pull requests:**

- Release 0.2.4a1 [\#24](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/24) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.4a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.4a1) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.3...0.2.4a1)

**Merged pull requests:**

- deprecate backend-client [\#23](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/23) ([JarbasAl](https://github.com/JarbasAl))
- Update spotifyd\_hooks.py [\#22](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/22) ([timonvanhasselt](https://github.com/timonvanhasselt))

## [0.2.3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.3) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.3a1...0.2.3)

**Merged pull requests:**

- Release 0.2.3a1 [\#21](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/21) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.3a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.3a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.2...0.2.3a1)

**Merged pull requests:**

- fix:allow\_latest\_backend\_client\_without\_refresh\_endpoint [\#20](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/20) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.2) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.2a1...0.2.2)

**Merged pull requests:**

- Release 0.2.2a1 [\#19](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/19) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.2a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.2a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.1...0.2.2a1)

**Merged pull requests:**

- fix:compat\_latest\_backend\_client [\#18](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/18) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.1a1...0.2.1)

**Merged pull requests:**

- Release 0.2.1a1 [\#16](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/16) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.1a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.1a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.0...0.2.1a1)

**Merged pull requests:**

- feat:semver [\#15](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/15) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.0](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.0) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/0.2.0a1...0.2.0)

## [0.2.0a1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/0.2.0a1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a8...0.2.0a1)

**Fixed bugs:**

- fix/stop [\#10](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/10) ([JarbasAl](https://github.com/JarbasAl))

**Merged pull requests:**

- feat:spotifyd\_integration [\#13](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/13) ([JarbasAl](https://github.com/JarbasAl))

## [V0.1.0a8](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a8) (2024-07-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a7...V0.1.0a8)

## [V0.1.0a7](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a7) (2024-07-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a6...V0.1.0a7)

## [V0.1.0a6](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a6) (2024-07-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a5...V0.1.0a6)

## [V0.1.0a5](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a5) (2024-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a4...V0.1.0a5)

## [V0.1.0a4](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a4) (2024-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a3...V0.1.0a4)

## [V0.1.0a3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a3) (2024-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.1.0a2...V0.1.0a3)

## [V0.1.0a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.1.0a2) (2024-02-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.0.0a5...V0.1.0a2)

**Merged pull requests:**

- feat/refresh\_oauth\_token [\#9](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/9) ([NeonJarbas](https://github.com/NeonJarbas))
- latest OCP [\#8](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/8) ([NeonJarbas](https://github.com/NeonJarbas))

## [V0.0.0a5](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.0.0a5) (2023-07-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.0.0a4...V0.0.0a5)

**Merged pull requests:**

- Extract device list from response [\#6](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/6) ([forslund](https://github.com/forslund))
- Unwrap Spotify uri [\#5](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/5) ([forslund](https://github.com/forslund))

## [V0.0.0a4](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.0.0a4) (2023-07-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.0.0a3...V0.0.0a4)

**Merged pull requests:**

- Warn if not configured [\#4](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/4) ([forslund](https://github.com/forslund))

## [V0.0.0a3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.0.0a3) (2023-07-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/V0.0.0a2...V0.0.0a3)

**Merged pull requests:**

- Update github action dependencies [\#3](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/3) ([forslund](https://github.com/forslund))
- Change Oauth token identifier [\#2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/2) ([forslund](https://github.com/forslund))

## [V0.0.0a2](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/tree/V0.0.0a2) (2023-06-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/compare/e87b1f36866c7960947d16e89094c4fc30811f46...V0.0.0a2)

**Merged pull requests:**

- Fix pip install [\#1](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/pull/1) ([forslund](https://github.com/forslund))



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
