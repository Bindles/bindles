from pathlib import Path

path = Path("README.md")
text = path.read_text()

old_posts = """[Sidekiq's wire format](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/sidekiq-wire-format),
[toggles](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/flags-without-a-service) and
[inbound-email](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/webhook-to-inbox)."""
new_posts = """[Sidekiq's wire format](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/sidekiq-wire-format),
[toggles](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/flags-without-a-service),
[inbound-email](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/webhook-to-inbox) and
[the Go auth port](https://bindles-rust-ports-qr8ppo.freebuff.site/blog/go-auth-port)."""
assert text.count(old_posts) == 1, text.count(old_posts)
text = text.replace(old_posts, new_posts)

old_row = "The site: landing page, four docs guides and five posts."
new_row = "The site: landing page, four docs guides and six posts."
assert text.count(old_row) == 1
text = text.replace(old_row, new_row)

old_domain = "https://bindles-rust-ports-qr8ppo.freebuff.site"
assert text.count(old_domain) == 16, text.count(old_domain)
text = text.replace(old_domain, "https://rust-ports-bnb0zs.freebuff.site")

path.write_text(text)
print("patched")
