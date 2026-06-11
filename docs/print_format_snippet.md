# Print Format Snippet

Use this in target DocType print formats when the signature should be displayed:

```html
{% if doc.custom_signature %}
<img src="{{ doc.custom_signature }}" style="height:80px;">
{% endif %}
```
