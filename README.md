# open-membership-engine

Check membership access across active and paused days.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Try `active(4,1,7,[(3,5)])` from app.py. The pause includes day 3 and excludes day 5. Duplicate pauses have no additional effect.

## Limitations

Integer service days with exclusive end dates. Pauses do not extend the subscription.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
