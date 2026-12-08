# Ruby contributions — December 2026

Five upstream Ruby pull requests, one for each issue. Every commit is authored as
`bindles <bindles@users.noreply.github.com>`.

## Batch

| PR | Issue | Repository | Change | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [2207](https://github.com/sinatra/sinatra/pull/2207) | [#2106](https://github.com/sinatra/sinatra/issues/2106) | `sinatra/sinatra` | Skip host authorization when protection is disabled | 16 tests, 33 assertions | open |
| [10079](https://github.com/jekyll/jekyll/pull/10079) | [#9627](https://github.com/jekyll/jekyll/issues/9627) | `jekyll/jekyll` | Inject LiveReload into pages without a head tag | direct BodyProcessor check | open |
| [725](https://github.com/meilisearch/meilisearch-ruby/pull/725) | [#703](https://github.com/meilisearch/meilisearch-ruby/issues/703) | `meilisearch/meilisearch-ruby` | Add `render_template` client method | 2 specs, HTTP stubs | open |
| [726](https://github.com/meilisearch/meilisearch-ruby/pull/726) | [#707](https://github.com/meilisearch/meilisearch-ruby/issues/707) | `meilisearch/meilisearch-ruby` | Add foreign keys settings methods | 3 specs, HTTP stubs | open |
| [1420](https://github.com/redis/redis-rb/pull/1420) | [#1340](https://github.com/redis/redis-rb/issues/1340) | `redis/redis-rb` | Make unsubscribe commands no-ops when not subscribed | 1 test, 3 assertions | open |

## Notes on checks

- Sinatra: `test/host_authorization_test.rb` passed with the local `rack-protection` and
  `sinatra-contrib` load paths.
- Jekyll: a direct `BodyProcessor` check passed for a normal head, an uppercase body close, and a
  page with no body tag. The repository test was added, but the full Jekyll test bundle was not
  installed locally.
- Meilisearch: both specs stub the HTTP calls. No Meilisearch server was available locally.
- Redis: the new test needs no Redis server because it checks the no-subscription path.

## AI disclosure

Meilisearch permits AI-assisted contributions when they are disclosed. Both Meilisearch PRs and
the Sinatra, Jekyll, and redis-rb PRs state that AI assistance was used.
