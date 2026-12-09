# Ruby and Rails contributions — December 2026

Five upstream Ruby pull requests and three upstream Rails-ecosystem pull requests, one for each
issue. Every commit is authored as `bindles <bindles@users.noreply.github.com>`.

## Ruby batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [2207](https://github.com/sinatra/sinatra/pull/2207) | [#2106](https://github.com/sinatra/sinatra/issues/2106) | `sinatra/sinatra` | Skip host authorization when protection is disabled | 16 tests, 33 assertions | open |
| [10079](https://github.com/jekyll/jekyll/pull/10079) | [#9627](https://github.com/jekyll/jekyll/issues/9627) | `jekyll/jekyll` | Inject LiveReload into pages without a head tag | direct BodyProcessor check, 4 cases | open |
| [725](https://github.com/meilisearch/meilisearch-ruby/pull/725) | [#703](https://github.com/meilisearch/meilisearch-ruby/issues/703) | `meilisearch/meilisearch-ruby` | Add `render_template` client method | 2 specs, HTTP stubs | open |
| [726](https://github.com/meilisearch/meilisearch-ruby/pull/726) | [#707](https://github.com/meilisearch/meilisearch-ruby/issues/707) | `meilisearch/meilisearch-ruby` | Add foreign keys settings methods | 4 specs, HTTP stubs | open |
| [1420](https://github.com/redis/redis-rb/pull/1420) | [#1340](https://github.com/redis/redis-rb/issues/1340) | `redis/redis-rb` | Make unsubscribe commands no-ops when not subscribed | focused split check; pub/sub tests updated | open |

## Rails batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [339](https://github.com/rails/importmap-rails/pull/339) | [#292](https://github.com/rails/importmap-rails/issues/292) | `rails/importmap-rails` | Read and write all configured importmap paths | shared path normalization; missing-path, duplicate-pin, CLI pin/unpin, and packager update/remove checks | open, 45 checks passing |
| [565](https://github.com/rails/sprockets-rails/pull/565) | [#519](https://github.com/rails/sprockets-rails/issues/519) | `rails/sprockets-rails` | Warn when no asset resolver is configured | warning test; base control run; CI dependency and isolation fixes | open, 12 checks passing |
| [627](https://github.com/rails/jbuilder/pull/627) | [#428](https://github.com/rails/jbuilder/issues/428) | `rails/jbuilder` | Document callable `key_format!` examples | standalone example produced `{"userId":1,"id":2}` | open, 25 checks passing |

## Notes on checks

- Sinatra: `test/host_authorization_test.rb` passed with the local `rack-protection` and
  `sinatra-contrib` load paths.
- Jekyll: a direct `BodyProcessor` check passed for a normal head, a header-only page, an uppercase
  body close, and a page with no body tag. The repository tests were added, but the full Jekyll test
  bundle was not installed locally.
- Meilisearch: both specs stub the HTTP calls. No Meilisearch server was available locally. The
  render-template payload follows the documented object schema, and its sample uses the
  documentation key `post_render_template_1`.
- Redis: a focused local check confirmed the unsubscribe no-op and that block-less subscribe still
  raises. The existing pub/sub tests were updated, but the full suite needs a Redis server, which is
  not available locally.
- Importmap: standalone checks cover the default-first path helper, reading two files, and updating
  or removing a pin in the file that defines it. The command tests boot a dummy Rails app and need
  the full test bundle; Nokogiri cannot build locally, so CI ran them. All 45 checks pass.
- Sprockets: a no-change control PR showed 8 of the 9 failing jobs also fail on `master`.
  The PR pins JSON below 3 for Sprockets 3, loads `logger` before ActiveSupport, fixes the
  `BroadcastLogger` test, and uses a per-test memory cache with separate asset prefixes. All 12
  checks pass.
- Jbuilder: the README example was run directly and produces unchanged `id` plus camelized
  `userId`.

## AI disclosure

Meilisearch permits AI-assisted contributions when they are disclosed. Every PR names the code,
tests, and documentation written with AI assistance.
