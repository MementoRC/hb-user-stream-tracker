# Changelog

This file is maintained by release-please from Conventional Commits.

## [0.1.1](https://github.com/MementoRC/hb-user-stream-tracker/compare/v0.1.0...v0.1.1) (2026-12-03)


### Features

* add UserStreamDataSourceProtocol structural port ([#48](https://github.com/MementoRC/hb-user-stream-tracker/issues/48)) ([6535f8a](https://github.com/MementoRC/hb-user-stream-tracker/commit/6535f8a1faa513b295a5bb54147e306a003ace1d))


### Bug Fixes

* back off on ConnectionError and align retry log with sleep ([#47](https://github.com/MementoRC/hb-user-stream-tracker/issues/47)) ([b4f2faf](https://github.com/MementoRC/hb-user-stream-tracker/commit/b4f2faf79edd3169270d529ca24cda49ee3eb29b))

## 0.1.0 (2026-11-24)

### Features

* Extracted `UserStreamTracker` (`user_stream_tracker.tracker`) and `UserStreamTrackerDataSource` (`user_stream_tracker.data_source`) from hummingbot as drop-in replacements (#1)
* `hb_compat` adapters for logger, async-utils and web-assistant
* ADR 0001 L2 layer and import boundaries enforced (import-linter)

### Build

* Dependencies pinned to hb-logger v0.2.0, hb-async-utils v0.1.2, hb-web-assistant v0.1.0
* ci-framework CI, security gates, pixi.lock committed, release-please adopted (#36)
