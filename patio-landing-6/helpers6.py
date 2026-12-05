#!/usr/bin/env python3
"""
Helpers copied from build_v5.py (Patio Experts landing 5), retuned for landing 6.
Elementor page-template JSON for "Patio_Experts_Single_and_Double_Carport_Packages.html".

LEAN build. The earlier pages wrapped almost every widget in its own container
(213 containers for 219 widgets on the before/after page). Rules here:

  * a container only exists to lay out MORE THAN ONE child
  * multi-column layouts use a Grid container, not a row of column containers
  * width / spacing / background / border / position go on the widget's own
    Advanced settings, never on a wrapper around it
  * badges, pills and eyebrows are single styled widgets
  * depth: section -> layout -> card -> widgets, never deeper

Pro widgets used: form (x2), nested-carousel (x1). No HTML/code widgets.
"""
import json, itertools, sys

IMG_BASE = "https://raw.githubusercontent.com/anirudhatalmale6-alt/aussie-carport-kits-elementor/main/images"

# ---------------------------------------------------------------- tokens
NAVY   = "#071521"
BLUE   = "#06A5EF"
BLUE2  = "#007EC0"
INK    = "#0B1C2B"
MUTED  = "#5F6D76"
LINE   = "#DFE7EC"
OFF    = "#F5F7F9"
GREEN  = "#0D785C"
WHITE  = "#FFFFFF"
BODY_F = "DM Sans"
HEAD_F = "Manrope"
WRAP   = "min(1230px, calc(100% - 56px))"
WRAP_M = "calc(100% - 34px)"
PHONE  = "1300 736 769"
TEL    = "tel:1300736769"

_ids = itertools.count(0x600000)
def eid():
    return format(next(_ids), '07x')

# ---------------------------------------------------------------- primitives
def dim(t, r, b, l, unit="px"):
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b),
            "left": str(l), "isLinked": t == r == b == l}
def rad(v): return dim(v, v, v, v)
def sl(size, unit="px"): return {"unit": unit, "size": size, "sizes": []}
def cu(expr): return {"unit": "custom", "size": expr, "sizes": []}
def gap(v, unit="px"):
    return {"unit": unit, "size": v, "column": str(v), "row": str(v), "isLinked": True}
def gapxy(col, row, unit="px"):
    return {"unit": unit, "size": col, "column": str(col), "row": str(row), "isLinked": False}

def typo(prefix="typography", size=None, weight=None, lh=None, ls=None, transform=None,
         size_t=None, size_m=None, family=BODY_F, lh_unit="em"):
    s = {f"{prefix}_typography": "custom"}
    if family:    s[f"{prefix}_font_family"] = family
    if size:      s[f"{prefix}_font_size"] = cu(size) if isinstance(size, str) else sl(size)
    if size_t:    s[f"{prefix}_font_size_tablet"] = sl(size_t)
    if size_m:    s[f"{prefix}_font_size_mobile"] = sl(size_m)
    if weight:    s[f"{prefix}_font_weight"] = str(weight)
    if lh:        s[f"{prefix}_line_height"] = sl(lh, lh_unit)
    if ls is not None:
        s[f"{prefix}_letter_spacing"] = cu(ls) if isinstance(ls, str) else sl(ls)
    if transform: s[f"{prefix}_text_transform"] = transform
    return s

def shadow(group, h, v, blur, spread, color):
    return {f"{group}_box_shadow_type": "yes",
            f"{group}_box_shadow": {"horizontal": h, "vertical": v, "blur": blur,
                                    "spread": spread, "color": color}}

def con(children=None, **st):
    st.setdefault("content_width", "full")
    st.setdefault("padding", dim(0, 0, 0, 0))     # Elementor's kit default is 10px
    st.setdefault("flex_gap", gap(0))
    if "width" in st:                              # desktop width never reaches mobile
        st.setdefault("width_tablet", st["width"])
        st.setdefault("width_mobile", st["width"])
    return {"id": eid(), "elType": "container", "settings": st,
            "elements": children or [], "isInner": False}

def grid(children, cols, cols_t=None, cols_m="1fr", rows="auto", rows_m=None,
         g=(0, 0), g_m=None, **st):
    """Grid container. Elementor defaults rows to repeat(2,1fr) and desktop columns
    to repeat(3,1fr), so both are always written explicitly at every breakpoint."""
    s = {"container_type": "grid",
         "grid_columns_grid": cu(cols),
         "grid_columns_grid_tablet": cu(cols_t or cols),
         "grid_columns_grid_mobile": cu(cols_m),
         "grid_rows_grid": cu(rows),
         "grid_rows_grid_tablet": cu(rows),
         "grid_rows_grid_mobile": cu(rows_m or rows),
         "grid_gaps": gapxy(g[0], g[1])}
    if g_m:
        s["grid_gaps_mobile"] = gapxy(g_m[0], g_m[1])
    s.update(st)
    return con(children, **s)

def section(children, bg=None, pad=(92, 92), pad_m=(68, 68), wrap=WRAP, wrap_m=WRAP_M,
            row=False, element_id=None, **extra):
    s = {"content_width": "boxed",
         "boxed_width": cu(wrap), "boxed_width_tablet": cu(wrap),
         "boxed_width_mobile": cu(wrap_m),
         "flex_direction": "row" if row else "column",
         "padding": dim(pad[0], 0, pad[1], 0),
         "padding_mobile": dim(pad_m[0], 0, pad_m[1], 0)}
    if row:
        s.update({"flex_direction_tablet": "column", "flex_direction_mobile": "column",
                  "flex_wrap": "nowrap"})
    if bg:
        s["background_background"] = "classic"; s["background_color"] = bg
    if element_id:
        s["_element_id"] = element_id
    s.update(extra)
    return con(children, **s)

def widget(wtype, **st):
    return {"id": eid(), "elType": "widget", "settings": st,
            "elements": [], "widgetType": wtype}

def adv(w, *, mt=None, mb=None, mr=None, ml=None, width=None, width_t=None, width_m=None,
        auto=False, align_self=None, grow=False, pad=None, pad_m=None, bg=None,
        border=None, border_m=None, border_color=None, radius=None, box_shadow=None,
        z=None, hide_m=False, hide_t=False, **extra):
    """Style a widget through its own Advanced tab instead of wrapping it."""
    s = w["settings"]
    if any(v is not None for v in (mt, mb, mr, ml)):
        s["_margin"] = dim(mt or 0, mr or 0, mb or 0, ml or 0)
    if auto:
        s["_element_width"] = "auto"
    if width is not None:
        s["_element_width"] = "initial"
        s["_element_custom_width"] = cu(width) if isinstance(width, str) else sl(width)
        for bp, v in (("tablet", width_t), ("mobile", width_m)):
            if v is not None:
                s[f"_element_width_{bp}"] = "initial"
                s[f"_element_custom_width_{bp}"] = cu(v) if isinstance(v, str) else sl(v)
    if align_self: s["_flex_align_self"] = align_self
    if grow:       s["_flex_size"] = "grow"
    if pad:        s["_padding"] = dim(*pad)
    if pad_m:      s["_padding_mobile"] = dim(*pad_m)
    if bg:
        s["_background_background"] = "classic"; s["_background_color"] = bg
    if border:
        s["_border_border"] = "solid"; s["_border_width"] = dim(*border)
        s["_border_color"] = border_color or LINE
    if border_m:
        s["_border_width_mobile"] = dim(*border_m)
    if radius is not None: s["_border_radius"] = rad(radius)
    if box_shadow:         s.update(shadow("_box_shadow", *box_shadow))
    if z is not None:      s["_z_index"] = z
    if hide_m: s["hide_mobile"] = "hidden-mobile"
    if hide_t: s["hide_tablet"] = "hidden-tablet"
    s.update(extra)
    return w

def heading(title, tag="div", color=INK, align=None, link=None, **ty):
    s = {"title": title, "header_size": tag, "title_color": color}
    if align: s["align"] = align
    if link:  s["link"] = {"url": link, "is_external": "", "nofollow": "",
                           "custom_attributes": ""}
    s.update(typo(**ty))
    return widget("heading", **s)

def text(html, color=MUTED, align=None, **ty):
    s = {"editor": html.replace("<p>", '<p style="margin:0">'), "text_color": color}
    if align: s["align"] = align
    ty.setdefault("lh", 1.55)
    s.update(typo(**ty))
    return widget("text-editor", **s)

def ticks(items, color=INK, icon_color=GREEN, size=15, weight=400, space=12,
          inline=False, icon="fas fa-check", icon_size=13):
    return widget("icon-list",
                  view="inline" if inline else "traditional",
                  icon_list=[{"text": t, "selected_icon": {"value": icon, "library": "fa-solid"},
                              "_id": eid()} for t in items],
                  space_between=gapxy(22, 9) if inline else sl(space),
                  icon_color=icon_color, icon_size=sl(icon_size), text_indent=sl(9),
                  text_color=color,
                  **typo(prefix="icon_typography", size=size, weight=weight, lh=1.48))

def button(label, link, kind="primary", full=False, full_m=True, compact=False):
    s = {"text": label, "size": "sm",
         "link": {"url": link, "is_external": "", "nofollow": "", "custom_attributes": ""},
         "border_radius": rad(9 if not compact else 8),
         "text_padding": dim(15, 12, 15, 12) if compact else dim(18, 22, 18, 22),
         "align": "justify" if full else "left"}
    if full_m: s["align_mobile"] = "justify"
    s.update(typo(size=16 if not compact else 15, weight=800, lh=1.25))
    palette = {
        "primary": (BLUE, WHITE, BLUE2, None),
        "dark":    (NAVY, WHITE, "#0D294C", None),
        "outline": (WHITE, NAVY, "#F2F6F9", "#DFE6ED"),
        "soft":    ("#EDF2F6", NAVY, "#E2E9EF", None),
    }[kind]
    bg, fg, hover, border = palette
    s.update({"background_background": "classic", "background_color": bg,
              "button_text_color": fg, "hover_color": fg,
              "button_background_hover_background": "classic",
              "button_background_hover_color": hover})
    if border:
        s.update({"border_border": "solid", "border_width": dim(1, 1, 1, 1),
                  "border_color": border, "button_hover_border_color": border})
    if kind in ("primary", "dark"):
        s.update(shadow("button_box_shadow", 0, 10, 24, 0, "rgba(0,0,0,0.14)"))
    return widget("button", **s)

def image(fname, h=None, h_t=None, h_m=None, radius=0, pos=None):
    s = {"image": {"url": f"{IMG_BASE}/{fname}", "id": "", "source": "library"},
         "image_size": "full", "width": sl(100, "%"), "image_border_radius": rad(radius)}
    if h:
        s["height"] = sl(h); s["object-fit"] = "cover"
        if h_t: s["height_tablet"] = sl(h_t)
        if h_m: s["height_mobile"] = sl(h_m)
    if pos: s["object-position"] = pos
    return widget("image", **s)

# ---------------------------------------------------------------- shared pieces
def eyebrow(t, color=BLUE, mb=12, align=None):
    return adv(heading(t, color=color, align=align, size=12, weight=900, lh=1.3,
                       ls="0.14em", transform="uppercase"), mb=mb)

def h1(t, color=WHITE):
    return heading(t, tag="h1", color=color, size="clamp(42px, 5.2vw, 70px)", size_m=43,
                   weight=800, lh=1.06, ls="-0.035em", family=HEAD_F)

def h2(t, color=INK, align=None):
    return heading(t, tag="h2", color=color, align=align, size="clamp(34px, 4vw, 54px)",
                   size_m=36, weight=800, lh=1.06, ls="-0.035em", family=HEAD_F)

def h3(t, color=INK, size=22, size_m=None):
    return heading(t, tag="h3", color=color, size=size, size_m=size_m, weight=800,
                   lh=1.15, ls="-0.035em", family=HEAD_F)

def section_head(kick, title, body=None, kick_color=BLUE, title_color=INK,
                 body_color=MUTED, maxw="min(790px, 100%)", mb=42):
    """Eyebrow + h2 + intro, each capped at the head width on the widget itself."""
    ws = [eyebrow(kick, color=kick_color),
          adv(h2(title, color=title_color), width=maxw, mb=0 if body else mb)]
    if body:
        ws.append(adv(text(f"<p>{body}</p>", color=body_color, size=18, size_m=16),
                      width=maxw, mt=17, mb=mb))
    return ws

def check_grid(items, color, icon_color, mt=24, mb=24):
    """2-up tick grid (1-up on phones). One single-item list per cell keeps the
    reading order 1 2 / 3 4 on desktop and 1 2 3 4 on a phone."""
    return grid([ticks([t], color=color, icon_color=icon_color, size=15, weight=700,
                       icon="fas fa-check-circle", icon_size=19) for t in items],
                cols="1fr 1fr", cols_m="1fr", g=(18, 10),
                margin=dim(mt, 0, mb, 0))

def form(name, fields, button_text, columns_gap=10, subject="New Patio Experts carport enquiry"):
    return widget(
        "form", form_name=name, form_fields=fields,
        input_size="md", show_labels="", mark_required="", label_position="above",
        button_text=button_text, button_size="sm", button_align="stretch",
        button_width="100",
        submit_actions=["email"],
        email_to="info@patioexperts.com.au",
        email_subject=subject,
        email_content="[all-fields]",
        email_from_name="Patio Experts Website",
        email_content_type="html",
        success_message="Thanks — we’ll be in touch shortly.",
        error_message="Something went wrong. Please call us on " + PHONE + ".",
        required_field_message="This field is required.",
        invalid_message="There’s a problem with one of the fields.",
        column_gap=gap(columns_gap), row_gap=gap(columns_gap),
        field_border_radius=rad(8), field_border_border="solid",
        field_border_width=dim(1, 1, 1, 1), field_border_color="#D8E0E7",
        field_background_color=WHITE, field_text_color="#1D2939",
        button_background_color=BLUE, button_text_color=WHITE,
        button_background_hover_color=BLUE2,
        button_border_radius=rad(9), button_text_padding=dim(18, 22, 18, 22),
        **typo(prefix="field_typography", size=16, weight=400),
        **typo(prefix="button_typography", size=16, weight=800))

def field(cid, ftype, placeholder, width="100", required=True, options=None):
    f = {"custom_id": cid, "field_type": ftype, "field_label": placeholder,
         "placeholder": placeholder, "required": "true" if required else "",
         "width": width, "width_mobile": "100", "_id": eid()}
    if options: f["field_options"] = options
    return f
