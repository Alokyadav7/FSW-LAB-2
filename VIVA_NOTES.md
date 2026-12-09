# Cubyc Fest Django Project — Viva Notes

## 1. How Context Reaches the Template
1. A browser sends an HTTP request (for example, `GET /` or `GET /event/1/`).
2. Django matches the URL in `fest_site/urls.py` -> `events/urls.py` and invokes the view function (`event_list` or `event_detail`) in `events/views.py`.
3. The view prepares a Python dictionary called the **context**, e.g. `{"events": events, "query": query}` or `{"event": event}`.
4. `render(request, "event_list.html", context)` wraps that dictionary in a Django template `Context`, resolves template variables like `{{ event.title }}` or `{{ query }}`, and returns an `HttpResponse` containing the rendered HTML.

## 2. How `{% extends %}` and `{% block %}` Work
- `templates/base.html` defines the shared outer layout (`<!DOCTYPE html>`, `<head>`, `<header>`, `<nav>`, `<footer>`) and marks customizable slots with `{% block title %}{% endblock %}` and `{% block content %}{% endblock %}`.
- Child templates (`event_list.html`, `event_detail.html`, `event_not_found.html`, `404.html`) start with `{% extends "base.html" %}` as their very first tag.
- Django loads `base.html`, replaces only the matching `{% block ... %}` sections with what the child defines, and keeps the header, navigation, stylesheet link, and footer DRY in one file.

## 3. How `{% for %}` and `{% empty %}` Work
- `{% for event in events %}` iterates over the `events` list passed from `event_list`.
- For each dictionary in the list, Django renders the HTML inside the loop body (`<article class="event-card">...</article>`).
- If `events` is empty (for instance, when `?q=zzzz` matches no event titles), Django skips the loop body and renders the `{% empty %}` block instead (`<p class="empty">No events found. Try a different search.</p>`).

## 4. What Each Template Filter Does
- `{{ event.title|upper }}`: Converts the event title string to uppercase letters (e.g., `CODESPRINT 24-HOUR HACKATHON`).
- `{{ event.date|date:"D, d M Y" }}`: Formats a real Python `datetime.date` object into a readable string like `Fri, 18 Dec 2026`.
- `{{ event.description|truncatewords:15 }}`: Keeps only the first 15 words of the description and appends an ellipsis (`…`) on the summary card.
- `seat{{ event.seats_left|pluralize }}`: Outputs nothing (`""`) when `seats_left` is `1` (`1 seat`) and outputs `"s"` for `0` or `> 1` (`6 seats`, `25 seats`).
- `{{ event.description|linebreaks }}`: Converts single and double newlines inside the full description on the detail page into HTML `<p>` and `<br>` tags.

## 5. Why `{% url %}` Is Better Than Hard-Coded Links
- `{% url 'event_list' %}` and `{% url 'event_detail' event.id %}` resolve URLs dynamically from the route `name=` in `events/urls.py`.
- **Single source of truth**: If a URL pattern changes later (e.g. changing `"event/<int:id>/"` to `"events/<int:id>/"`), every template link updates automatically without editing HTML files.
- **Fail-fast safety**: If a route name or required argument is wrong, Django raises a `NoReverseMatch` error immediately instead of silently creating broken links.
