# Ruby and Rails contributions — December 2026

Status checked 23 December 2026, with a follow-up after the latest CI runs. Twenty-seven Ruby pull requests
(twenty open, two merged, five closed unmerged) and twenty-six Rails-ecosystem pull requests
(twenty-four open, two merged). Every Ruby and
Rails PR description states AI assistance; missing disclosures were added on 18 December and
on 22 December for the newer Rails PRs.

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
| [1436](https://github.com/redis/redis-rb/pull/1436) | [#1426](https://github.com/redis/redis-rb/issues/1426) | `redis/redis-rb` | Pass `inherit_socket` to transport config and support Sentinel | internals `inherit_socket` tests 2 runs, 8 assertions; RuboCop clean | open, mergeable, clean; approved by maintainer; no fork check-runs |
| [1437](https://github.com/redis/redis-rb/pull/1437) | [#1427](https://github.com/redis/redis-rb/issues/1427) | `redis/redis-rb` | Map all redis-client timeout errors to `Redis::TimeoutError`; preserve timeout through `watch` cleanup | timeout mapping 1 run, 8 assertions; transactions 32 runs, 54 assertions; distributed transactions 18 runs, 40 assertions; RuboCop clean | open, mergeable, clean; approved by maintainer; no fork check-runs |
| [1438](https://github.com/redis/redis-rb/pull/1438) | [#1428](https://github.com/redis/redis-rb/issues/1428) | `redis/redis-rb` | Translate subscription socket errors, use cluster error translator, add `SubscribedClient#connected?` | subscription error and `connected?` tests 4 runs, 6 assertions; publish/subscribe 18 runs, 51 assertions (excluding shell-dependent timeout test); RuboCop clean | open, mergeable, clean; approved by maintainer; no fork check-runs |
| [1439](https://github.com/redis/redis-rb/pull/1439) | [#1429](https://github.com/redis/redis-rb/issues/1429) | `redis/redis-rb` | Accept splatted keys in `zunionstore`, `zinterstore`, and `zdiffstore` | zset store tests 2 runs, 22 assertions | open, mergeable, clean; maintainer feedback addressed in `13b5846`; waiting re-review; no fork check-runs |
| [1440](https://github.com/redis/redis-rb/pull/1440) | [#1430](https://github.com/redis/redis-rb/issues/1430) | `redis/redis-rb` | Add `Redis#lpos` and documented `Redis::Distributed#lpos` | lpos 1 run, 8 assertions; distributed lists 30 runs, 68 assertions; RuboCop clean | open, mergeable, clean; bot finding and maintainer feedback addressed in `d8f3ef6`; waiting re-review; no fork check-runs |
| [1441](https://github.com/redis/redis-rb/pull/1441) | [#1431](https://github.com/redis/redis-rb/issues/1431) | `redis/redis-rb` | Track selected database and default typed keyspace subscriptions to it | selected-db tests 48 runs, 215 assertions under RESP3/RESP2; pipelining 34 runs, 79 assertions; transactions 33 runs, 56 assertions; cluster reply-block tests 4 runs, 5 assertions; RuboCop clean | **closed unmerged** 21 Dec 2026; maintainer said SELECT tracking was deliberately removed in 5.0 for core-path risk, narrowed #1431 to typed helper defaults; replaced by #1442 |
| [1442](https://github.com/redis/redis-rb/pull/1442) | [#1431](https://github.com/redis/redis-rb/issues/1431) | `redis/redis-rb` | Default typed keyspace subscriptions to the client's configured database | manager tests 49 runs, 227 assertions; keyspace notification tests 10 runs, 40 assertions; full `test:redis` 1160 runs, 7778 assertions; RuboCop clean | open, mergeable, clean; 3 commits (head `e8650c8`); Codex review completed with no findings; maintainer feedback addressed; waiting re-review; no fork check-runs |
| [799](https://github.com/ruby/rake/pull/799) | [#364](https://github.com/ruby/rake/issues/364) | `ruby/rake` | Show output redirection in verbose `sh` command echo, including `err:`, `2>&1`, and integer append modes | 43 tests, 66 assertions; syntax check | open, mergeable; unstable; no fork check-runs |
| [800](https://github.com/ruby/rake/pull/800) | [#501](https://github.com/ruby/rake/issues/501) | `ruby/rake` | Quote arguments and environment values with spaces in `sh` command output | 34 tests, 55 assertions; syntax check | **closed unmerged**; duplicate of open PR #794 |
| [2217](https://github.com/sinatra/sinatra/pull/2217) | [#2011](https://github.com/sinatra/sinatra/issues/2011) | `sinatra/sinatra` | Support `Forwarded` header in `Rack::Protection::IPSpoofing` | IPSpoofing spec 13 examples, 0 failures; syntax check | open, mergeable; AI disclosure |
| [2221](https://github.com/sinatra/sinatra/pull/2221) | [#2196](https://github.com/sinatra/sinatra/issues/2196) (related) | `sinatra/sinatra` | Cover `allow_if` behavior for `HttpOrigin` requests without `Origin` | rack-protection `http_origin_spec.rb` 23 examples, 0 failures; syntax check | open, mergeable; unstable; no fork check-runs; AI disclosure |
| [735](https://github.com/meilisearch/meilisearch-ruby/pull/735) | [#694](https://github.com/meilisearch/meilisearch-ruby/issues/694) | `meilisearch/meilisearch-ruby` | Document search limit behavior with client-side filtering | docs only; `ruby -c`; RuboCop clean; `git diff --check` | open, mergeable, blocked; docs only; CodeRabbit wording feedback addressed; 1 check in progress; AI disclosure |
| [1443](https://github.com/redis/redis-rb/pull/1443) | [#955](https://github.com/redis/redis-rb/issues/955) | `redis/redis-rb` | Support `unwatch` in cluster mode | mock-cluster check 2 runs, 4 assertions; RuboCop clean; syntax check | open, mergeable, clean; approved by maintainer; Codex review clean; no fork check-runs |
| [1444](https://github.com/redis/redis-rb/pull/1444) | [#909](https://github.com/redis/redis-rb/issues/909) | `redis/redis-rb` | Remember AUTH credentials and selected database across reconnects and forks; track pipeline and raw transaction state from raw replies | auth reconnect tests 29 runs, 111 assertions (4 Windows fork skips) under RESP3/RESP2; pipelining 33 runs, 78 assertions; transactions 30 runs, 50 assertions; RuboCop clean; `git diff --check` | **closed unmerged** 22 Dec 2026; maintainer said redis-rb does not track connection state changed by manual stateful commands (AUTH, SELECT), deliberate since 5.0; issue #909 closed |

## Rails batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [339](https://github.com/rails/importmap-rails/pull/339) | [#292](https://github.com/rails/importmap-rails/issues/292) | `rails/importmap-rails` | Read and write all configured importmap paths; include engine initializer paths | paths 2 runs, 2 assertions; packager 23 runs, 49 assertions; npm 17 runs, 44 assertions; CI | open, mergeable, clean; 45/45 checks pass; earlier DNS failure resolved on rerun; branch rebased on current `main` |
| [565](https://github.com/rails/sprockets-rails/pull/565) | [#519](https://github.com/rails/sprockets-rails/issues/519) | `rails/sprockets-rails` | Warn when no asset resolver is configured | warning test; base control run; CI dependency and isolation fixes | open, 12 checks passing |
| [627](https://github.com/rails/jbuilder/pull/627) | [#428](https://github.com/rails/jbuilder/issues/428) | `rails/jbuilder` | Document callable `key_format!` examples | standalone example produced `{"userId":1,"created_at":"2026-12-21"}` | open, mergeable, clean; 25/25 checks pass; review comments addressed |
| [567](https://github.com/rails/sprockets-rails/pull/567) | [#496](https://github.com/rails/sprockets-rails/issues/496) | `rails/sprockets-rails` | Ignore inline source maps and `.map` paths in `SourcemappingUrlProcessor` | `test_sourcemapping_url_processor.rb` 5 runs/5 assertions; `test_helper.rb` 103 runs/628 assertions; syntax checks | open, mergeable, clean; 12/12 checks pass; AI disclosure |
| [568](https://github.com/rails/sprockets-rails/pull/568) | [#398](https://github.com/rails/sprockets-rails/issues/398) | `rails/sprockets-rails` | Clarify `config.assets.resolve_with` defaults | docs only; verified against railtie code; `git diff --check` | **merged** 18 Dec 2026; later shared CI fixes made #565/#567/#570 pass 12/12 |
| [340](https://github.com/rails/importmap-rails/pull/340) | [#286](https://github.com/rails/importmap-rails/issues/286) | `rails/importmap-rails` | Document importmap pin paths and package specifiers | docs only; `git diff --check` | **merged** 18 Dec 2026; 45 checks passing |
| [294](https://github.com/rails/propshaft/pull/294) | [#257](https://github.com/rails/propshaft/issues/257) | `rails/propshaft` | Resolve absolute and protocol-relative `sourceMappingURL` URLs, including nested paths and query/fragment suffixes | source-map tests 16 runs, 42 assertions (1 pre-existing Windows CRLF failure); `load_path_test` 12 runs, 18 assertions; syntax check | open, mergeable, clean; 16/16 checks pass |
| [342](https://github.com/rails/importmap-rails/pull/342) | [#319](https://github.com/rails/importmap-rails/issues/319) | `rails/importmap-rails` | Sanitize leading `#` in vendored package filenames | packager 20 runs, 36 assertions; importmap 40 runs, 147 assertions (1 pre-existing Windows integrity failure) | open, mergeable; 45 checks reported; AI disclosure |
| [343](https://github.com/rails/importmap-rails/pull/343) | [#293](https://github.com/rails/importmap-rails/issues/293) | `rails/importmap-rails` | Detect outdated versions for specific file pins and CDN URL pins | npm 18 runs, 50 assertions; `git diff --check` | open, mergeable; 45 checks reported; AI disclosure |
| [344](https://github.com/rails/importmap-rails/pull/344) | [#276](https://github.com/rails/importmap-rails/issues/276) | `rails/importmap-rails` | Reject dot-relative pin paths and name missing pins in warnings | importmap 41 runs, 157 assertions (1 pre-existing Windows integrity failure); `git diff --check` | open, mergeable; 45 checks reported; AI disclosure |
| [569](https://github.com/rails/sprockets-rails/pull/569) | [#548](https://github.com/rails/sprockets-rails/issues/548) | `rails/sprockets-rails` | Raise a narrow AssetNotFound for non-precompiled resolver lookups | helper tests 117 runs, 652 assertions; `git diff --check` | open, mergeable, clean; 12/12 checks pass; AI disclosure |
| [570](https://github.com/rails/sprockets-rails/pull/570) | [#512](https://github.com/rails/sprockets-rails/issues/512) | `rails/sprockets-rails` | Register asset URL postprocessor after config initializers | syntax checks; `git diff --check`; focused railtie test blocked locally on Windows session-store dependency | open, mergeable, clean; 12/12 checks pass; AI disclosure |
| [628](https://github.com/rails/jbuilder/pull/628) | [#454](https://github.com/rails/jbuilder/issues/454) | `rails/jbuilder` | Strip UTF-8 BOM from jbuilder templates | template tests 41 runs, 96 assertions; `git diff --check` | open, mergeable; 25 checks reported; AI disclosure |
| [629](https://github.com/rails/jbuilder/pull/629) | [#493](https://github.com/rails/jbuilder/issues/493) | `rails/jbuilder` | Add regression tests for serializing classes | jbuilder 81 runs, 130 assertions; template 41 runs, 96 assertions; `git diff --check` | open, mergeable; 25 checks reported; AI disclosure |
| [60814](https://github.com/rails/rails/pull/60814) | [#60624](https://github.com/rails/rails/issues/60624) | `rails/rails` | Report failsafe errors raised by the exceptions app | show_exceptions tests 11 runs, 62 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60816](https://github.com/rails/rails/pull/60816) | [#34964](https://github.com/rails/rails/issues/34964) | `rails/rails` | Avoid validating and saving records twice in cyclic autosave associations | focused tests 228 runs, 722 assertions; related suite 171 runs, 366 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60817](https://github.com/rails/rails/pull/60817) | [#20954](https://github.com/rails/rails/issues/20954) | `rails/rails` | Reset dependent delete_all association after deleting records | focused tests 353 runs, 1078 assertions; related suite 189 runs, 515 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60819](https://github.com/rails/rails/pull/60819) | [#38707](https://github.com/rails/rails/issues/38707) | `rails/rails` | Persist user-assigned values equal to type defaults on non-null columns without defaults | new test 1 run, 1 assertion; dirty tests 199 runs, 619 assertions with 6 pre-existing timezone errors (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60820](https://github.com/rails/rails/pull/60820) | [#44479](https://github.com/rails/rails/issues/44479) | `rails/rails` | Update touch attributes in memory when incrementing with touch | counter cache 199 runs/622 assertions; persistence 212 runs/649 assertions; touch_later 11 runs/32 assertions; RuboCop keyword-arguments check clean | open, mergeable, clean; RuboCop offense fixed in `5f12532`; 2/2 checks pass (Buildkite 139888); AI disclosure added 22 Dec |
| [60823](https://github.com/rails/rails/pull/60823) | [#32912](https://github.com/rails/rails/issues/32912) | `rails/rails` | Fix polymorphic_name for subclasses that are not using STI | inheritance file 86 runs/202 assertions with 1 unrelated Ractor subprocess error; association route 1 run/3 assertions; autosave 1 run/3 assertions | open, mergeable, clean; same-table subclass tests fixed in `c620419`; 2/2 checks pass (Buildkite 139889); AI disclosure added 22 Dec |
| [60824](https://github.com/rails/rails/pull/60824) | [#32803](https://github.com/rails/rails/issues/32803) | `rails/rails` | Wrap has_and_belongs_to_many *_ids attributes in wrap_parameters | params_wrapper tests 32 runs, 43 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60825](https://github.com/rails/rails/pull/60825) | [#50645](https://github.com/rails/rails/issues/50645) | `rails/rails` | Don't assign array where values from through scope to new join records | has_many_through tests 190 runs, 517 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60827](https://github.com/rails/rails/pull/60827) | [#46684](https://github.com/rails/rails/issues/46684) | `rails/rails` | Fix YAML serialized Hash attributes raising Psych::DisallowedClass when assigned a HashWithIndifferentAccess | yaml_column 28 runs/32 assertions; serialized_attribute 123 runs/223 assertions; nested_attributes 171 runs/366 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60828](https://github.com/rails/rails/pull/60828) | [#17887](https://github.com/rails/rails/issues/17887) | `rails/rails` | Evaluate through association source scopes with the through record | has_one_through tests 64 runs, 185 assertions; related suites pass (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60830](https://github.com/rails/rails/pull/60830) | [#42716](https://github.com/rails/rails/issues/42716) | `rails/rails` | Fix preloading scoped has_one through associations across databases | associations 142 runs/482 assertions; has_one_through 62 runs/183 assertions; has_many_through 189 runs/515 assertions (PR body) | open, mergeable, clean; 2/2 checks pass; AI disclosure added 22 Dec |
| [60834](https://github.com/rails/rails/pull/60834) | [#41010](https://github.com/rails/rails/issues/41010) | `rails/rails` | Avoid join alias collision with joined table names | standalone SQLite harnesses: dot-notation joins, nested joins, hash conditions, eager `.references` regression; syntax checks | open, mergeable, clean; rebased on current `main` with dot-notation handling; Buildkite 140013 passed (74/74 steps); GitHub statuses success; AI disclosure |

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
  three-primary cluster.   PR #1441 was closed unmerged on 21 December after the maintainer narrowed
  #1431 to the typed subscription helper defaults and asked to leave SELECT tracking and CHANGELOG
  changes out. Replacement PR #1442 touches only `lib/redis/keyspace_notifications/manager.rb` and its tests;
  its second commit adds docs and tests (`3f000fa`); manager tests pass 49 runs/227 assertions,
  keyspace notification tests 10 runs/40 assertions, full `test:redis` passes 1160 runs/7778 assertions
  with 3 skips, Codex found no issues, and RuboCop is clean. PR #1444 fixes all five Codex findings from
  21 December in `fcad939`: refresh tracked selected database and queued transaction state after connection
  changes, track raw replies before coercion/error handling, and handle raw MULTI/EXEC and blocking commands
  inside pipelines and transactions. A follow-up Codex review on `fcad939` found three more issues, all
  fixed in `f74cdee`: block-form `multi` collects state from raw EXEC replies before raising inner command
  errors, pipeline futures resolve in order before a batch error propagates, and raw Symbol AUTH/SELECT
  verbs normalize through `command_name`. A further Codex review on `f74cdee` found that cluster
  transactions were moved off the driver's `multi` API; `84c7929` restores the `Cluster::Client#multi`
  path for cluster clients and keeps the raw-reply path for standalone and Sentinel clients. Focused
  auth-reconnect tests pass 29 runs/111 assertions (4 Windows fork skips) under RESP3/RESP2, pipelining
  33/78, transactions 30/50, and RuboCop and `git diff --check` are clean. A local stub confirmed the
  cluster branch calls `multi` and not `pipelined`; the live cluster suite was not rerun for #1444.
- Importmap: standalone checks cover the default-first path helper, reading two files, updating
  or removing a pin in the file that defines it, and missing optional/default paths. The command
  path boots the Rails application so paths added by engine/railtie initializers are included;
  `test/dummy/lib/dummy_importmap_engine.rb` adds a test path and `test/commands_test.rb` verifies
  `packages` reads it. The branch was rebased onto current `main`, conflicts were resolved, all
  seven commit authors were normalized to `bindles <bindles@users.noreply.github.com>`, and the
  README now documents multi-path CLI behavior. All 45 CI checks pass after a rerun; the earlier
  failure was a transient DNS error for `ga.jspm.io` in
  `PackagerIntegrationTest#test_successful_downloads_from_live_service`.
- Sprockets: shared CI fixes pin JSON below 3 for Sprockets 3, load `logger` before ActiveSupport,
  avoid `BroadcastLogger` stubs, isolate railtie test state and memory caches, and drop the Ruby 3.2
  Rails main job that cannot resolve dependencies. PRs #565, #567, #569, and #570 now pass all 12
  checks. The no-change control PR #566 is closed.
- Jbuilder: the README example was updated to combine callable shorthand with a `:created_at`
  ternary, and the direct example produced the expected camelized key and date. Both review
  comments were replied to; all 25 checks pass.
- Sprockets #496: a standalone harness using the changed processor checked the normal rewrite, an
  inline data URI source map, and a webpack `sourceURL` containing `.map.js`; `ruby -c` passed on
  both changed Ruby files. After the shared CI fixes, all 12 matrix jobs pass, including the older
  Ruby and Sprockets 3 combinations.
- Sprockets #568 and importmap #340: documentation-only changes checked with `git diff --check`;
  no tests were run. Both were merged on 18 Dec 2026. PR #340 passed all 45 CI checks, and
  sprockets #567/#570 now pass all 12 after the shared CI fixes.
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
  #567 and #570 also pass all 12 checks after the shared CI fixes; #570's focused test could not
  run locally on Windows because of the session-store dependency. Redis
  #1443 passed Codex review with no findings; no live Redis Cluster was available, so it was
  checked with a mock cluster. Meilisearch #735 is docs only; CodeRabbit wording feedback was
  addressed.
- 22 Dec audit: no new human comments or reviews on tracked PRs; Redis #1444 had nine Codex findings
  across four reviews (fixed in `fcad939`, `f74cdee`, and `84c7929`, all replied to), Redis #1442 had no
  new findings, and Rails #60820/#60823 had Buildkite failures that were fixed. The 12 newer Rails PRs (#60814, #60816, #60817, #60819, #60820,
  #60823, #60824, #60825, #60827, #60828, #60830, #60834) are now recorded; #60820 and #60823 passed
  their rerun Buildkite builds 139888 and 139889 (all 140 jobs finished, both GitHub statuses success).
  Local focused checks for #60823 passed the two failing tests (association route 1 run/3 assertions;
  autosave 1 run/3 assertions) and the inheritance file had 86 runs/202 assertions with one unrelated
  Ractor subprocess error from the manual load-path run. For #60820, `Style/KeywordArgumentsMerging`
  passes on the changed line. AI disclosures were added to all 12 newer Rails PR bodies on 22 Dec.
- Follow-up after CI and feedback: Sprockets #567/#570 and importmap #339 are fully green (12/12 and
  45/45). Importmap #339's earlier failure was a transient DNS error resolved by rerunning CI.
  Redis #1436, #1437, #1438, and #1443 are approved by the maintainer; #1439, #1440, and #1442
  addressed feedback in `13b5846`, `d8f3ef6`, and `e8650c8` and await re-review. Redis #1444 was
  closed unmerged on 22 Dec: the maintainer said redis-rb does not track connection state changed
  by manual stateful commands (AUTH, SELECT), deliberate since 5.0; issue #909 was closed.
  Rails #60834 was rebased onto current `main` with a marker that distinguishes dot-notation table
  references from association hash references, preserving hash behavior while keeping real join
  tables addressable. Local SQLite harnesses cover direct/nested dot joins, hash conditions, and
  the eager `.references("author")` query that an earlier prototype broke. The first Buildkite run
  failed that eager query; the marker fix is pushed as `f49a31b` and passed Buildkite build 140013
  (74/74 steps, 6m42s) with both GitHub statuses green. Sinatra extra coverage was submitted as
  PR #2221 (`043da526`); its HttpOrigin spec passes 23 examples/0 failures.

## Recoverable or preserved work

- **Redis #1424**: all five commits remain on `Bindles/redis-rb` branch `audit-2026-12` at
  `3e98fe8`; its work has been split into open PRs #1436–#1440 and replacement #1442.
- **Sinatra extra test**: submitted as PR #2221 from `Bindles/sinatra` branch
  `fix/http-origin-missing-origin-spec` at `043da526`; the commit author email was normalized to
  `bindles <bindles@users.noreply.github.com>`. The preserved branch `bindles/sinatra-http-origin-spec`
  remains reachable on the fork at the old commit `51e94e7e`.
- The once_cell #301 recovery and Rust local-clone check are in
  [README.md](README.md#recovered-or-preserved-work-18-dec-audit).

## AI disclosure

All twenty-seven Ruby PR descriptions and all twenty-six Rails PR descriptions state AI assistance.
Missing disclosures on Jekyll #10080 and Redis #1425 were added on 18 December; #1424 was also
updated. Missing disclosures on the newer Rails PRs #60814, #60816, #60817, #60819, #60820, #60823,
#60824, #60825, #60827, #60828, #60830, and #60834 were added on 22 December. New PRs #2215, #799,
#10096, #2216, #10097, #800, #294, #1436–#1444, #342–#344, #569–#570, #628–#629, #2217, #2221, and
#735 include disclosures.
