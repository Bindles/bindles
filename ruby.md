# Ruby and Rails contributions — December 2026

Status checked 21 December 2026. Twenty-five Ruby pull requests (nineteen open, two merged, four
closed unmerged) and fourteen Rails-ecosystem pull requests (twelve open, two merged). Every Ruby and
Rails PR description states AI assistance; missing disclosures were added on 18 December, and
the new PRs include disclosures.

The local commits and replacement once_cell PR use `bindles <bindles@users.noreply.github.com>`.
Several older remote PR heads were force-pushed with `bindlez@gmail.com`; the commits are present,
but their author email was not rewritten in this audit. See [README.md](README.md) for the full
identity and recovery notes.

## Ruby batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [2207](https://github.com/sinatra/sinatra/pull/2207) | [#2106](https://github.com/sinatra/sinatra/issues/2106) | `sinatra/sinatra` | Allow any host when protection is disabled | 17 runs, 35 assertions | open, unstable; review feedback addressed, waiting re-review; no fork check-runs |
| [2215](https://github.com/sinatra/sinatra/pull/2215) | [#2208](https://github.com/sinatra/sinatra/issues/2208) | `sinatra/sinatra` | Disable legacy XSS filter by default in `XSSHeader` | 15 examples, 0 failures; syntax check | open, mergeable; unstable; no fork check-runs |
| [2216](https://github.com/sinatra/sinatra/pull/2216) | [#1869](https://github.com/sinatra/sinatra/issues/1869) | `sinatra/sinatra` | Convert Rack 3.1 `Rack::BadRequest` errors to `Sinatra::BadRequest` | request tests 21/249; routing tests 121/404; 2 existing skips; syntax check | open, mergeable; unstable; no fork check-runs |
| [10079](https://github.com/jekyll/jekyll/pull/10079) | [#9627](https://github.com/jekyll/jekyll/issues/9627) | `jekyll/jekyll` | Inject LiveReload into pages without a head tag | direct BodyProcessor check, 4 cases | open, blocked; waiting review; no fork check-runs |
| [10080](https://github.com/jekyll/jekyll/pull/10080) | [#10012](https://github.com/jekyll/jekyll/issues/10012) | `jekyll/jekyll` | Stop using deprecated Gemfile platform names | 14 tests, 53 assertions; `bundle lock` check | open, blocked; waiting review; no fork check-runs |
| [10096](https://github.com/jekyll/jekyll/pull/10096) | [#9638](https://github.com/jekyll/jekyll/issues/9638) | `jekyll/jekyll` | Document local test dependencies and common issues | docs only; source/generated docs sync check; `git diff --check` | open, blocked; waiting review; no fork check-runs |
| [10097](https://github.com/jekyll/jekyll/pull/10097) | [#8091](https://github.com/jekyll/jekyll/issues/8091) | `jekyll/jekyll` | Add the Cache API tutorial to the menu and refresh it against current `Jekyll::Cache` | tutorial data test 2 runs, 20 assertions; YAML/front matter and cache behavior checks; `git diff --check` | open, mergeable; blocked; waiting review; no fork check-runs |
| [725](https://github.com/meilisearch/meilisearch-ruby/pull/725) | [#703](https://github.com/meilisearch/meilisearch-ruby/issues/703) | `meilisearch/meilisearch-ruby` | Add `render_template` client method | HTTP-stub and live-server specs (4 examples); RuboCop clean | open, mergeable; blocked; bot review comments addressed, waiting human review; 1 check passes |
| [726](https://github.com/meilisearch/meilisearch-ruby/pull/726) | [#707](https://github.com/meilisearch/meilisearch-ruby/issues/707) | `meilisearch/meilisearch-ruby` | Add foreign keys settings methods | live-server specs (8 examples); related settings 84 examples pass; RuboCop clean | open, mergeable; blocked; bot comments addressed, waiting human review; 1 check skipped |
| [1420](https://github.com/redis/redis-rb/pull/1420) | [#1340](https://github.com/redis/redis-rb/issues/1340) | `redis/redis-rb` | Make unsubscribe commands no-ops when not subscribed | focused split check; pub/sub tests updated | **closed unmerged**; author closed after reviewer said it hid a pool misconfiguration and changed behavior; replaced by #1421 |
| [1421](https://github.com/redis/redis-rb/pull/1421) | [#1340](https://github.com/redis/redis-rb/issues/1340) | `redis/redis-rb` | Document that pub/sub needs a dedicated connection | docs only; reviewer feedback addressed | **merged** 17 Dec 2026 |
| [1424](https://github.com/redis/redis-rb/pull/1424) | — | `redis/redis-rb` | Fork safety, timeout classes, pub/sub errors, command gaps, database tracking | focused protocol/command/connection/database checks; 5 commits | **closed unmerged**; maintainer asked for separate issues and one PR per issue; work split into #1436–#1441 and preserved on fork branch `audit-2026-12` at `3e98fe8` |
| [1425](https://github.com/redis/redis-rb/pull/1425) | [#1422](https://github.com/redis/redis-rb/issues/1422) | `redis/redis-rb` | Bump `redis-client` to 0.32.0 | tested against standalone, sentinel and cluster in PR body | **merged** 17 Dec 2026; 55 checks passing |
| [1436](https://github.com/redis/redis-rb/pull/1436) | [#1426](https://github.com/redis/redis-rb/issues/1426) | `redis/redis-rb` | Pass `inherit_socket` to transport config and support Sentinel | internals `inherit_socket` tests 2 runs, 8 assertions; RuboCop clean | open, mergeable, clean; maintainer simplification addressed; no fork check-runs |
| [1437](https://github.com/redis/redis-rb/pull/1437) | [#1427](https://github.com/redis/redis-rb/issues/1427) | `redis/redis-rb` | Map all redis-client timeout errors to `Redis::TimeoutError`; preserve timeout through `watch` cleanup | timeout mapping 1 run, 8 assertions; transactions 32 runs, 54 assertions; distributed transactions 18 runs, 40 assertions; RuboCop clean | open, mergeable, clean; bot findings and maintainer feedback addressed; no fork check-runs |
| [1438](https://github.com/redis/redis-rb/pull/1438) | [#1428](https://github.com/redis/redis-rb/issues/1428) | `redis/redis-rb` | Translate subscription socket errors, use cluster error translator, add `SubscribedClient#connected?` | subscription error and `connected?` tests 4 runs, 6 assertions; publish/subscribe 18 runs, 51 assertions (excluding shell-dependent timeout test); RuboCop clean | open, mergeable, clean; bot finding and maintainer feedback addressed; no fork check-runs |
| [1439](https://github.com/redis/redis-rb/pull/1439) | [#1429](https://github.com/redis/redis-rb/issues/1429) | `redis/redis-rb` | Accept splatted keys in `zunionstore`, `zinterstore`, and `zdiffstore` | zset store tests 2 runs, 22 assertions | open, mergeable, clean; no fork check-runs |
| [1440](https://github.com/redis/redis-rb/pull/1440) | [#1430](https://github.com/redis/redis-rb/issues/1430) | `redis/redis-rb` | Add `Redis#lpos` and documented `Redis::Distributed#lpos` | lpos 1 run, 8 assertions; distributed lists 30 runs, 68 assertions; RuboCop clean | open, mergeable, clean; bot finding addressed; no fork check-runs |
| [1441](https://github.com/redis/redis-rb/pull/1441) | [#1431](https://github.com/redis/redis-rb/issues/1431) | `redis/redis-rb` | Track selected database and default typed keyspace subscriptions to it | selected-db tests 48 runs, 215 assertions under RESP3/RESP2; pipelining 34 runs, 79 assertions; transactions 33 runs, 56 assertions; cluster reply-block tests 4 runs, 5 assertions; RuboCop clean | **closed unmerged** 21 Dec 2026; maintainer said SELECT tracking was deliberately removed in 5.0 for core-path risk, narrowed #1431 to typed helper defaults; replaced by #1442 |
| [1442](https://github.com/redis/redis-rb/pull/1442) | [#1431](https://github.com/redis/redis-rb/issues/1431) | `redis/redis-rb` | Default typed keyspace subscriptions to the client's configured database | manager tests 48 runs, 206 assertions; keyspace notification tests 10 runs, 40 assertions; focused new tests 2 runs, 20 assertions; RuboCop clean | open, mergeable, clean; Codex review completed with no findings; waiting human review; no fork check-runs |
| [799](https://github.com/ruby/rake/pull/799) | [#364](https://github.com/ruby/rake/issues/364) | `ruby/rake` | Show output redirection in verbose `sh` command echo, including `err:`, `2>&1`, and integer append modes | 43 tests, 66 assertions; syntax check | open, mergeable; unstable; no fork check-runs |
| [800](https://github.com/ruby/rake/pull/800) | [#501](https://github.com/ruby/rake/issues/501) | `ruby/rake` | Quote arguments and environment values with spaces in `sh` command output | 34 tests, 55 assertions; syntax check | **closed unmerged**; duplicate of open PR #794 |
| [2217](https://github.com/sinatra/sinatra/pull/2217) | [#2011](https://github.com/sinatra/sinatra/issues/2011) | `sinatra/sinatra` | Support `Forwarded` header in `Rack::Protection::IPSpoofing` | IPSpoofing spec 13 examples, 0 failures; syntax check | open, mergeable; AI disclosure |
| [735](https://github.com/meilisearch/meilisearch-ruby/pull/735) | [#694](https://github.com/meilisearch/meilisearch-ruby/issues/694) | `meilisearch/meilisearch-ruby` | Document search limit behavior with client-side filtering | docs only; `ruby -c`; RuboCop clean; `git diff --check` | open, mergeable, blocked; docs only; CodeRabbit wording feedback addressed; 1 check in progress; AI disclosure |
| [1443](https://github.com/redis/redis-rb/pull/1443) | [#955](https://github.com/redis/redis-rb/issues/955) | `redis/redis-rb` | Support `unwatch` in cluster mode | mock-cluster check 2 runs, 4 assertions; RuboCop clean; syntax check | open, mergeable, clean; Codex review clean; no fork check-runs |

## Rails batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [339](https://github.com/rails/importmap-rails/pull/339) | [#292](https://github.com/rails/importmap-rails/issues/292) | `rails/importmap-rails` | Read and write all configured importmap paths; include engine initializer paths | paths 2 runs, 2 assertions; packager 23 runs, 49 assertions; npm 17 runs, 44 assertions; CI | open, mergeable; 44/45 checks pass; only failure is a live-service DNS error for `ga.jspm.io`; branch rebased on current `main` |
| [565](https://github.com/rails/sprockets-rails/pull/565) | [#519](https://github.com/rails/sprockets-rails/issues/519) | `rails/sprockets-rails` | Warn when no asset resolver is configured | warning test; base control run; CI dependency and isolation fixes | open, 12 checks passing |
| [627](https://github.com/rails/jbuilder/pull/627) | [#428](https://github.com/rails/jbuilder/issues/428) | `rails/jbuilder` | Document callable `key_format!` examples | standalone example produced `{"userId":1,"created_at":"2026-12-21"}` | open, mergeable, clean; 25/25 checks pass; review comments addressed |
| [567](https://github.com/rails/sprockets-rails/pull/567) | [#496](https://github.com/rails/sprockets-rails/issues/496) | `rails/sprockets-rails` | Ignore inline source maps and `.map` paths in `SourcemappingUrlProcessor` | syntax checks; standalone regression harness (normal rewrite, inline data URI, webpack `sourceURL`); CI test-suite jobs | open, mergeable; 5 checks pass, 8 pre-existing base failures (same as #566) |
| [568](https://github.com/rails/sprockets-rails/pull/568) | [#398](https://github.com/rails/sprockets-rails/issues/398) | `rails/sprockets-rails` | Clarify `config.assets.resolve_with` defaults | docs only; verified against railtie code; `git diff --check` | **merged** 18 Dec 2026; 5 checks passing, 8 pre-existing base failures (same as #566) |
| [340](https://github.com/rails/importmap-rails/pull/340) | [#286](https://github.com/rails/importmap-rails/issues/286) | `rails/importmap-rails` | Document importmap pin paths and package specifiers | docs only; `git diff --check` | **merged** 18 Dec 2026; 45 checks passing |
| [294](https://github.com/rails/propshaft/pull/294) | [#257](https://github.com/rails/propshaft/issues/257) | `rails/propshaft` | Resolve absolute and protocol-relative `sourceMappingURL` URLs, including nested paths and query/fragment suffixes | source-map tests 16 runs, 42 assertions (1 pre-existing Windows CRLF failure); `load_path_test` 12 runs, 18 assertions; syntax check | open, mergeable, clean; 16/16 checks pass |
| [342](https://github.com/rails/importmap-rails/pull/342) | [#319](https://github.com/rails/importmap-rails/issues/319) | `rails/importmap-rails` | Sanitize leading `#` in vendored package filenames | packager 20 runs, 36 assertions; importmap 40 runs, 147 assertions (1 pre-existing Windows integrity failure) | open, mergeable; 45 checks reported; AI disclosure |
| [343](https://github.com/rails/importmap-rails/pull/343) | [#293](https://github.com/rails/importmap-rails/issues/293) | `rails/importmap-rails` | Detect outdated versions for specific file pins and CDN URL pins | npm 18 runs, 50 assertions; `git diff --check` | open, mergeable; 45 checks reported; AI disclosure |
| [344](https://github.com/rails/importmap-rails/pull/344) | [#276](https://github.com/rails/importmap-rails/issues/276) | `rails/importmap-rails` | Reject dot-relative pin paths and name missing pins in warnings | importmap 41 runs, 157 assertions (1 pre-existing Windows integrity failure); `git diff --check` | open, mergeable; 45 checks reported; AI disclosure |
| [569](https://github.com/rails/sprockets-rails/pull/569) | [#548](https://github.com/rails/sprockets-rails/issues/548) | `rails/sprockets-rails` | Treat non-precompiled assets as not found for asset resolvers | helper tests 105 runs, 632 assertions; `git diff --check` | open, mergeable; 4 checks pass, 9 fail in bundle resolution because `railties` requires Ruby >= 3.3.5; AI disclosure |
| [570](https://github.com/rails/sprockets-rails/pull/570) | [#512](https://github.com/rails/sprockets-rails/issues/512) | `rails/sprockets-rails` | Register asset URL postprocessor after config initializers | railtie tests 29 runs, 111 assertions (2 unrelated Windows `/dev/null` errors); `git diff --check` | open, mergeable; 4 checks pass, 9 fail in bundle resolution because `railties` requires Ruby >= 3.3.5; AI disclosure |
| [628](https://github.com/rails/jbuilder/pull/628) | [#454](https://github.com/rails/jbuilder/issues/454) | `rails/jbuilder` | Strip UTF-8 BOM from jbuilder templates | template tests 41 runs, 96 assertions; `git diff --check` | open, mergeable; 25 checks reported; AI disclosure |
| [629](https://github.com/rails/jbuilder/pull/629) | [#493](https://github.com/rails/jbuilder/issues/493) | `rails/jbuilder` | Add regression tests for serializing classes | jbuilder 81 runs, 130 assertions; template 41 runs, 96 assertions; `git diff --check` | open, mergeable; 25 checks reported; AI disclosure |

## Notes on checks

- Sinatra: `test/host_authorization_test.rb` passed with 17 runs and 35 assertions. The review
  added CHANGELOG and README notes, plus a test for `protection, except: ...`. PR #2216 added an
  end-to-end 400 test in `test/routing_test.rb`; request tests passed 21 runs/249 assertions and
  routing tests passed 121 runs/404 assertions with 2 existing skips. No fork CI checks appeared.
- Jekyll: a direct `BodyProcessor` check passed for a normal head, a header-only page, an uppercase
  body close, and a page with no body tag. The full Jekyll test bundle was not installed locally.
  PR #10080 ran `test/test_new_command.rb` with 14 tests and 53 assertions and checked a generated
  site with `bundle lock`. PR #10097 refreshes the Cache API tutorial against
  `lib/jekyll/cache.rb`, adds `test/test_tutorials_data.rb` (2 runs, 20 assertions), and verifies
  the tutorial menu and docs stay in sync.
- Meilisearch: a real Meilisearch 1.60.2 server ran the render-template live specs (4 examples,
  0 failures) and foreign-key live specs (8 examples, 0 failures). Related settings specs passed
  84 examples; 2 unrelated embedder tests timed out downloading model assets. RuboCop is clean
  on both branches. Render-template payloads follow the documented object schema and use the key
  `post_render_template_1`; the doc comment notes `/render-template` is stable in 1.60 and earlier
  versions need `renderRoute`. Bot findings were addressed; human review is still pending.
- Redis: the closed #1424 work was split into #1436–#1441, one issue per PR; #1441 was then closed
  unmerged and replaced by #1442. #1436 passes internals `inherit_socket` tests 2/8; #1437 passes
  timeout mapping 1/8, transactions 32/54, and distributed transactions 18/40; #1438 passes
  subscription error and `connected?` tests 4/6 and publish/subscribe 18/51 (excluding the
  pre-existing shell-dependent `test_subscribe_past_a_timeout`); #1439
  passes zset store tests 2/22; #1440 passes lpos 1/8 and distributed lists 30/68; #1441 passes
  selected-db tests 48/215, pipelining 34/79, transactions 33/56, and standalone cluster
  reply-block tests 4/5; cluster tests do not need a live cluster. RuboCop is clean on changed files. The latest #1441
  review fixes bind batch selections to the executing socket, share raw transaction state across
  pipeline boundaries, order synthesized EXEC selections by command, skip converters after
  deferred pipeline errors, preserve raw transactions across non-aborting errors, stage
  pipeline bookkeeping before reply converters run, honor a duplicate URL database, expose the
  completed batch database to converters, track immediate RESET replies in transactions, track
  standalone MULTI RESET from actual replies, snapshot mutable raw and staged SELECT arguments,
  forward cluster block-form transactions, rebuild staged commands on a protocol fallback retry, and
  snapshot mutable pipeline and nested-transaction command arguments, and re-raise standalone
  transaction converter errors in standalone and cluster transactions, deep-snapshot staged command
  arguments, preserve the first standalone transaction error, and ignore replies canceled by a
  reset/restarted standalone transaction, and share transaction EXEC positions when commands
  are queued through the enclosing pipeline, and discard nested transaction replies canceled by
  RESET. Deferred replies also re-check converted future values so returned exceptions are raised.
  Array-form raw commands are normalized before selection tracking, and cluster mode is detected from
  the cluster class even when `nodes:` is omitted.
  Earlier WSL runs
  passed full `test:redis` (1159–1172 runs, 3 skips) and live-cluster command files (35 runs, 196
  assertions). Bot review findings were addressed and replied to; maintainer feedback on #1436–#1438
  was addressed in 801a440, 48e4753, and 3ab8768 and replied to; all fork PRs still need
  maintainer CI approval. PR #1425 was verified with Ruby 4.0.6, Redis 8.12.2, standalone,
  replica + 3 sentinels, and a 6-node cluster. The full cluster suite still needs a live
  three-primary cluster. PR #1441 was closed unmerged on 21 December after the maintainer narrowed
  #1431 to the typed subscription helper defaults and asked to leave SELECT tracking and CHANGELOG
  changes out. Replacement PR #1442 touches only `lib/redis/keyspace_notifications/manager.rb` and its tests;
  manager tests pass 48 runs/206 assertions, keyspace notification tests 10 runs/40 assertions, focused
  tests 2 runs/20 assertions, and RuboCop is clean.
- Importmap: standalone checks cover the default-first path helper, reading two files, updating
  or removing a pin in the file that defines it, and missing optional/default paths. The command
  path boots the Rails application so paths added by engine/railtie initializers are included;
  `test/dummy/lib/dummy_importmap_engine.rb` adds a test path and `test/commands_test.rb` verifies
  `packages` reads it. The branch was rebased onto current `main`, conflicts were resolved, all
  seven commit authors were normalized to `bindles <bindles@users.noreply.github.com>`, and the
  README now documents multi-path CLI behavior. 44 of 45 CI checks pass; the only failure is the
  live-service test `PackagerIntegrationTest#test_successful_downloads_from_live_service`, with a
  DNS error for `ga.jspm.io` (the job needs a maintainer rerun).
- Sprockets: a no-change control PR showed 8 of the 9 failing jobs also fail on `master`.
  The PR pins JSON below 3 for Sprockets 3, loads `logger` before ActiveSupport, fixes the
  `BroadcastLogger` test, and uses a per-test memory cache with separate asset prefixes. All 12
  checks pass. The control PR #566 is closed.
- Jbuilder: the README example was updated to combine callable shorthand with a `:created_at`
  ternary, and the direct example produced the expected camelized key and date. Both review
  comments were replied to; all 25 checks pass.
- Sprockets #496: a standalone harness using the changed processor checked the normal rewrite, an
  inline data URI source map, and a webpack `sourceURL` containing `.map.js`; `ruby -c` passed on
  both changed Ruby files. The 5 passing CI jobs ran the test suite; the 8 failing jobs fail during
  `bundle lock` on base `master` too (same as control PR #566) because current `railties` requires
  Ruby >= 3.3.5.
- Sprockets #568 and importmap #340: documentation-only changes checked with `git diff --check`;
  no tests were run. Both were merged on 18 Dec 2026. PR #340 passed all 45 CI checks; PR
  #568's 8 failing jobs are the same base failures as #567.
- Sinatra #2208: `bundle exec rspec spec/lib/rack/protection/xss_header_spec.rb` in `rack-protection`
  passed with 15 examples and 0 failures; `ruby -c` passed on the changed file. The default header
  is now `0`, while `xss_mode: :block` keeps `1; mode=block`.
- Rake #364: `test/test_rake_file_utils.rb` passed with 43 tests and 66 assertions; `ruby -c`
  passed on `lib/rake/file_utils.rb`. Verbose `sh` output and failure messages now show
  `> path` for string `out:` values, `>> path` for append-mode arrays, `err:` redirects, `2>&1`,
  and integer `File::APPEND` modes.
- Jekyll #9638: documentation-only change; verified `.github/CONTRIBUTING.markdown` and generated
  `docs/_docs/contributing.md` match; `git diff --check` passed. No tests were run.
- Sinatra #1869: `test/request_test.rb` passed with 21 runs and 249 assertions, and
  `test/routing_test.rb` passed 121 runs/404 assertions (2 existing skips); `ruby -c` passed on
  `lib/sinatra/base.rb`. The new tests check Rack 3.1+ `Rack::BadRequest` handling and an
  end-to-end 400 response.
- Rake #501: PR #800 was closed because issue #501 already has open PR #794. Before closing,
  `test/test_rake_file_utils.rb` passed with 34 tests and 55 assertions and `ruby -c` passed on
  `lib/rake/file_utils.rb`; the branch `fix-sh-quote-spaces` is preserved on the fork.
- Propshaft #257: focused tests now cover nested absolute JS/CSS paths and query/fragment
  suffixes; the source-map test file passed 16 runs with 42 assertions and 1 pre-existing Windows
  CRLF failure in the unrelated `sourceless.css` comment test that failed before this change.
  `ruby -c` passed on `lib/propshaft/compiler/source_mapping_urls.rb`, and `git diff --check`
  passed. The CSS fixture list in `test/propshaft/load_path_test.rb` was updated; that file passed
  with 12 runs and 18 assertions. All 16 GitHub CI checks pass (15 test matrix jobs across Ruby
  3.3, 3.4, and 4.0 with Rails 7.0-8.1, plus rubocop). Local runs used installed Rails 8.1.4.1
  with temporary Bundler/action_cable test stubs because Gemfile.lock pins Rails 8.1.3 and lacks
  the Windows platform.
- Jekyll #8091: parsed tutorial front matter and `docs/_data/tutorials.yml`; the refreshed Cache
  API tutorial matches current cache behavior, and `test/test_tutorials_data.rb` passed 2 runs/20
  assertions. `git diff --check` passed. The full Jekyll suite was not run locally.
- New 21 Dec batch: #342–#344 (importmap-rails), #569–#570 (sprockets-rails), #628–#629 (jbuilder),
  #2217 (sinatra #2011), #735 (meilisearch-ruby docs), and #1443 (redis-rb cluster unwatch) are open
  and each PR body has an AI disclosure. Sinatra #2196 already has open PR #2195, so #2011 is the
  replacement issue. Importmap and jbuilder CI are fully green (45/45 and 25/25 checks). Sprockets
  CI fails only on older Ruby matrix jobs because base `railties` requires Ruby >= 3.3.5. Redis
  #1443 passed Codex review with no findings; no live Redis Cluster was available, so it was
  checked with a mock cluster. Meilisearch #735 is docs only; CodeRabbit wording feedback was
  addressed.

## Recoverable or preserved work

- **Redis #1424**: all five commits remain on `Bindles/redis-rb` branch `audit-2026-12` at
  `3e98fe8`; its work has been split into open PRs #1436–#1440 and replacement #1442.
- **Sinatra extra branch**: `Bindles/sinatra` branch `bindles/sinatra-http-origin-spec` at
  `51e94e7e` adds one RSpec case for `allow_if` on requests without an Origin. It has no PR, and
  its commit uses `bindles2@gmail.com`, so it would need an author fix before submission.
- The once_cell #301 recovery and Rust local-clone check are in
  [README.md](README.md#recovered-or-preserved-work-18-dec-audit).

## AI disclosure

All twenty-five Ruby PR descriptions and all fourteen Rails PR descriptions state AI assistance.
Missing disclosures on Jekyll #10080 and Redis #1425 were added on 18 December; #1424 was also
updated. New PRs #2215, #799, #10096, #2216, #10097, #800, #294, #1436–#1443, #342–#344,
#569–#570, #628–#629, #2217, and #735 include disclosures.
