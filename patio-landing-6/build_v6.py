#!/usr/bin/env python3
"""
Elementor page-template JSON for "patio_experts_final_with_your_photos.html" (landing 6).

Same LEAN rules as landing 5 (build_v5.py):
  * a container only exists to lay out MORE THAN ONE child
  * multi-column layouts are one Grid container, not a row of column containers
  * spacing / backgrounds / borders / absolute positioning live on the widget's own
    Advanced settings, never on a wrapper
  * cards that are only text (steps, advantages) are a single styled text widget

Pro used: form (x1), sticky header, custom_css (form pills, 2-col package list,
photo captions, quote-card accent). No HTML/code widgets.
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers6 import *          # noqa: F401,F403  (tokens + primitives from build_v5)
from helpers6 import _ids        # noqa: F401

DARK = "#061929"                 # text on the blue buttons
PALE = "#E9F6FC"
KICK = "#008BD0"
LEAD = "#5D6A75"

def img(fname, alt, h=None, h_t=None, h_m=None, radius=0, pos=None, link=None,
        width=None, width_m=None):
    w = image(fname, h=h, h_t=h_t, h_m=h_m, radius=radius, pos=pos)
    w["settings"]["image"]["alt"] = alt
    if width:                       # fixed-width image (logo), left aligned
        w["settings"].update(width=sl(width), width_mobile=sl(width_m or width),
                             align="left")
    if link:
        w["settings"]["link_to"] = "custom"
        w["settings"]["link"] = {"url": link, "is_external": "", "nofollow": "",
                                 "custom_attributes": ""}
    return w

def btn(label, link, kind="primary", full=False, full_m=False):
    pal = {"primary": (BLUE, DARK, "#37BBF7", None),
           "dark":    (NAVY, WHITE, "#16374A", None),
           "outline": ("rgba(255,255,255,0.065)", WHITE, "rgba(255,255,255,0.13)",
                       "rgba(255,255,255,0.45)")}[kind]
    bg, fg, hover, border = pal
    s = {"text": label, "size": "sm",
         "link": {"url": link, "is_external": "", "nofollow": "", "custom_attributes": ""},
         "border_radius": rad(10), "text_padding": dim(16, 22, 16, 22),
         "align": "justify" if full else "left",
         "background_background": "classic", "background_color": bg,
         "button_text_color": fg, "hover_color": fg,
         "button_background_hover_background": "classic",
         "button_background_hover_color": hover}
    if full_m: s["align_mobile"] = "justify"
    if border:
        s.update({"border_border": "solid", "border_width": dim(1, 1, 1, 1),
                  "border_color": border, "button_hover_border_color": border})
    if kind == "primary":
        s.update(shadow("button_box_shadow", 0, 8, 25, 0, "rgba(0,153,226,0.18)"))
    s.update(typo(size=14, weight=800, lh=1.1))
    return widget("button", **s)

def kicker(t, color=KICK, mb=13):
    return adv(heading(t, color=color, size=11, weight=800, lh=1.4, ls="0.16em",
                       transform="uppercase"), mb=mb)

def eyeline():
    """The 34 x 3 px blue bar above each section heading."""
    return adv(widget("divider", style="solid", weight=sl(3), color=BLUE, width=sl(34),
                      gap=sl(0), align="left"), mb=15)

def h2x(t, color=INK, size="clamp(33px, 4vw, 52px)", size_m=36):
    return heading(t, tag="h2", color=color, size=size, size_m=size_m, weight=800,
                   lh=1.14, ls="-0.052em", family=HEAD_F)

def lead(t, color=LEAD, size=17, size_m=14):
    return text(f"<p>{t}</p>", color=color, size=size, size_m=size_m, lh=1.75)

def section_top(kick, title, body):
    """Kicker + h2 on the left, lead on the right, bottom-aligned: ONE grid."""
    k, h = kicker(kick), h2x(title)
    s = [eyeline(), k, h, adv(lead(body), _grid_column="custom", _grid_column_custom="2",
                              _grid_row="custom", _grid_row_custom="1 / span 3",
                              _grid_column_mobile="custom", _grid_column_custom_mobile="1",
                              _grid_row_mobile="custom", _grid_row_custom_mobile="auto",
                              align_self="end")]
    return grid(s, cols="minmax(0, 1fr) minmax(0, 640px)", cols_t="minmax(0, 1fr) minmax(0, 440px)",
                cols_m="minmax(0, 1fr)", g=(24, 0), g_m=(0, 14), margin=dim(0, 0, 38, 0),
                margin_mobile=dim(0, 0, 30, 0), grid_align_items="end")

# ================================================================ 0. TOPLINE + HEADER
topline = section([
    text('<p><span style="color:#06A5EF">●</span>&nbsp; Sydney &amp; Blue Mountains · '
         'Carport supply + installation</p>', color="#DCEAF1", size=10, size_m=9, lh=1.4,
         weight=800, ls="0.12em", transform="uppercase"),
    adv(text(f'<p>Questions? <a href="{TEL}" style="color:#ffffff">Call {PHONE}</a></p>',
             color="#DCEAF1", size=10, lh=1.4, weight=800, ls="0.1em",
             transform="uppercase"), hide_m=True),
], bg="#0C2333", pad=(10, 10), pad_m=(8, 8), row=True,
   flex_direction_tablet="row", flex_direction_mobile="row",
   flex_justify_content="space-between", flex_justify_content_mobile="center",
   flex_align_items="center", flex_gap=gap(18),
   border_border="solid", border_width=dim(0, 0, 1, 0), border_color="rgba(255,255,255,0.08)")

def nav(label, href):
    return adv(heading(label, color="#BDCBD4", link=href, size=12, weight=700, lh=1.2),
               hide_t=True, hide_m=True, **{"_margin": dim(0, 17, 0, 0)})

header = section([
    adv(img("pe6-logo.webp", "Patio Experts", link="#top", width=144, width_m=143),
        grow=True),
    nav("Carport packages", "#packages"), nav("Our projects", "#projects"),
    nav("How it works", "#process"), nav("FAQs", "#faqs"),
    adv(text(f'<p style="text-align:right"><span style="display:block;font-size:9px;'
             f'letter-spacing:.13em;color:#8FA6B5;font-weight:800">SPEAK WITH OUR TEAM</span>'
             f'<a href="{TEL}" style="color:#ffffff">{PHONE}</a></p>', color=WHITE, size=14,
             weight=800, lh=1.3, ls="-0.02em"), hide_m=True, ml=8),
    adv(widget("icon", selected_icon={"value": "fas fa-phone-alt", "library": "fa-solid"},
               link={"url": TEL, "is_external": "", "nofollow": "", "custom_attributes": ""},
               primary_color=WHITE, size=sl(16)),
        hide_t=True, auto=True, hide_desktop="hidden-desktop", pad=(10, 11, 10, 11),
        border=(1, 1, 1, 1), border_color="rgba(255,255,255,0.26)", radius=9),
    btn("Get Free Quote ↗", "#quote"),
], bg=NAVY, pad=(0, 0), pad_m=(0, 0), row=True, min_height=sl(80), min_height_mobile=sl(67),
   flex_direction_tablet="row", flex_direction_mobile="row", flex_wrap="nowrap",
   flex_align_items="center", flex_gap=gap(17), flex_gap_mobile=gap(10),
   border_border="solid", border_width=dim(0, 0, 1, 0), border_color="rgba(255,255,255,0.09)",
   sticky="top", sticky_on=["desktop", "tablet", "mobile"], z_index=40,
   **shadow("box_shadow", 0, 6, 30, 0, "rgba(0,0,0,0.09)"))
header["settings"]["custom_css"] = (
    # the 4 nav links sit just before the phone block, pushed right by the logo
    "selector .elementor-widget-button .elementor-button{white-space:nowrap}"
    "@media(max-width:767px){selector .elementor-widget-button .elementor-button"
    "{padding:12px 13px;font-size:11px}}")

# ================================================================ 1. HERO
hero_points = grid([ticks([t], color="#E9F4F9", icon_color="#84D7FF", size=12, weight=700,
                          icon="fas fa-check-circle", icon_size=18)
                    for t in ["Single carports from <strong>$6,690*</strong>",
                              "Double carports from <strong>$9,490*</strong>",
                              "Engineered aluminium frame",
                              "Clear written supply + install quote"]],
                   cols="1fr 1fr", cols_t="1fr", cols_m="1fr 1fr", g=(18, 16), g_m=(12, 12),
                   width=cu("min(595px, 100%)"))
for _w in hero_points["elements"]:
    for _it in _w["settings"]["icon_list"]:
        _it["selected_icon"] = {"value": "far fa-check-circle", "library": "fa-regular"}

hero_copy = con([
    kicker("<span style=\"display:inline-block;width:28px;height:1px;background:#06A5EF;"
           "vertical-align:middle;margin-right:12px\"></span>Sydney carport builders · "
           "Supply &amp; install", color="#87D8FF", mb=26),
    adv(heading('Your new carport.<br>Fully supplied <span style="color:#77D5FF">&amp; '
                'installed.</span>', tag="h1", color=WHITE, size="clamp(43px, 4.7vw, 70px)",
                size_t=48, size_m=40, weight=800, lh=1.07, ls="-0.065em", family=HEAD_F),
        width="min(690px, 100%)", mb=22),
    adv(text("<p>Engineered aluminium carports with genuine COLORBOND® roofing. From a single "
             "driveway cover to a custom carport, we coordinate the materials and professional "
             "installation — so you don't have to.</p>", color="#C7D6DF", size=17, size_m=14,
             lh=1.72), width="min(560px, 100%)", mb=31),
    hero_points,
    adv(text('<p><span style="float:left;display:grid;place-items:center;width:36px;height:36px;'
             'border-radius:50%;background:rgba(6,165,239,.17);border:1px solid '
             'rgba(42,178,246,.25);color:#72D1FF;font-size:17px;margin-right:12px">✓</span>'
             '<strong style="color:#ffffff;font-weight:700">Know roughly what you want?'
             '</strong><br>You only need a suburb and a few details to get started.</p>',
             color="#B4C7D2", size=12, lh=1.55),
        mt=36, pad=(25, 0, 0, 0), border=(1, 0, 0, 0), border_color="rgba(255,255,255,0.21)",
        hide_m=True),
], flex_direction="column", width=cu("calc(54% - 50px)"), width_tablet=sl(100, "%"),
   width_mobile=sl(100, "%"))

def ffield(cid, ftype, label, width="100", required=True, placeholder="", **extra):
    f = {"custom_id": cid, "field_type": ftype, "field_label": label,
         "placeholder": placeholder, "required": "true" if required else "",
         "width": width, "width_mobile": width if width == "50" else "100", "_id": eid()}
    f.update(extra)
    return f

def hidden_param(param):
    tag = ('[elementor-tag id="%s" name="request-arg" settings="%%7B%%22request_type%%22%%3A'
           '%%22get%%22%%2C%%22param_name%%22%%3A%%22%s%%22%%7D"]' % (eid(), param))
    return ffield(param, "hidden", param, required=False, __dynamic__={"field_value": tag})

quote_form = widget(
    "form", form_name="Hero quote",
    form_fields=[
        ffield("full_name", "text", "Your name", "50", placeholder="Full name"),
        ffield("mobile", "tel", "Mobile number", "50", placeholder="04xx xxx xxx"),
        ffield("suburb_postcode", "text", "Your suburb / postcode",
               placeholder="e.g. Penrith, NSW"),
        ffield("carport_type", "radio", "What are you looking for?", required=False,
               field_options="Single carport\nDouble carport\nCustom size",
               inline_list="elementor-subgroup-inline", field_value="Single carport"),
        ffield("more_details", "checkbox", "", required=False,
               field_options="Add more details (optional)"),
        ffield("email", "email", "Email address (optional)", required=False,
               placeholder="you@example.com"),
        ffield("notes", "textarea", "Project notes (optional)", required=False, rows=2,
               placeholder="Approx. dimensions, roof type or any questions"),
        ffield("lead_source", "hidden", "lead_source", required=False,
               field_value="google-ads-landing-page"),
        hidden_param("gclid"), hidden_param("gbraid"), hidden_param("wbraid"),
        hidden_param("utm_source"), hidden_param("utm_medium"),
        hidden_param("utm_campaign"), hidden_param("utm_term"), hidden_param("utm_content"),
    ],
    input_size="sm", show_labels="true", mark_required="true", label_position="above",
    button_text="Get My Free Carport Quote ↗", button_size="sm", button_width="100",
    submit_actions=["email"], email_to="info@patioexperts.com.au",
    email_subject="New carport quote request - Patio Experts (landing 6)",
    email_content="[all-fields]", email_from_name="Patio Experts Website",
    email_content_type="html",
    custom_messages="yes",
    success_message="Thanks — we’ll be in touch shortly to talk through your carport.",
    error_message=f"Something went wrong. Please call us on {PHONE}.",
    required_field_message="This field is required.",
    invalid_message="There’s a problem with one of the fields.",
    column_gap=gap(12), row_gap=gap(13), label_spacing=sl(7),
    label_color="#263A48", mark_required_color="#263A48",
    **typo(prefix="label_typography", size=11, weight=800, lh=1.3),
    field_border_radius=rad(8), field_border_border="solid",
    field_border_width=dim(1, 1, 1, 1), field_border_color="#DBE3E9",
    field_background_color="#F8FAFB", field_text_color="#1B2C39",
    **typo(prefix="field_typography", size=14, weight=400),
    button_background_color=BLUE, button_text_color=DARK,
    button_background_hover_color="#37BBF7", button_hover_color=DARK,
    button_border_radius=rad(9), button_text_padding=dim(17, 22, 17, 22),
    **typo(prefix="button_typography", size=14, weight=800),
    custom_css=(
        # the 3 carport choices as pill buttons, like the design
        "selector .elementor-field-type-radio .elementor-field-subgroup{display:grid;"
        "grid-template-columns:repeat(3,1fr);gap:8px}"
        "selector .elementor-field-type-radio .elementor-field-option{margin:0;position:relative}"
        "selector .elementor-field-type-radio input{position:absolute;opacity:0;"
        "pointer-events:none}"
        "selector .elementor-field-type-radio .elementor-field-option label{display:flex;"
        "min-height:40px;align-items:center;justify-content:center;text-align:center;"
        "border:1px solid #DBE4EB;border-radius:8px;background:#F8FAFB;font-size:11px;"
        "font-weight:800;color:#5D6B78;padding:6px 4px;cursor:pointer;margin:0;width:100%}"
        "selector .elementor-field-type-radio input:checked+label{background:#E6F7FF;"
        "border-color:#00A7F5;color:#006BA6;box-shadow:inset 0 0 0 1px #00A7F5}"
        "selector .elementor-field-type-radio input:focus-visible+label{outline:3px solid "
        "#56C8FB;outline-offset:2px}"
        "selector .elementor-field-textual{min-height:44px}"
        # optional fields stay folded until "+ Add more details" is ticked
        "selector .elementor-field-group-email,selector .elementor-field-group-notes{display:none}"
        "selector .elementor-form-fields-wrapper:has(.elementor-field-group-more_details "
        "input:checked) .elementor-field-group-email,selector .elementor-form-fields-wrapper:has("
        ".elementor-field-group-more_details input:checked) .elementor-field-group-notes"
        "{display:flex}"
        "selector .elementor-field-group-more_details>label{display:none}"
        "selector .elementor-field-group-more_details .elementor-field-option{margin:0}"
        "selector .elementor-field-group-more_details input{position:absolute;opacity:0}"
        "selector .elementor-field-group-more_details .elementor-field-option label{color:#006EA8;"
        "font-size:11px;font-weight:800;cursor:pointer;margin:0}"
        "selector .elementor-field-group-more_details .elementor-field-option label:before"
        "{content:'+';font-size:16px;margin-right:8px}"
        "selector .elementor-field-group-more_details input:checked+label:before{content:'−'}"))

quote_card = con([
    text('<p style="display:flex;justify-content:space-between;gap:15px;margin:0">'
         '<span style="color:#008ACB;font-size:10px;letter-spacing:.16em;font-weight:800;'
         'text-transform:uppercase">Start with a free enquiry</span><span style="color:#7B8A95;'
         'font-size:10px;letter-spacing:.04em;font-weight:700">~ 30 seconds</span></p>',
         size=10, lh=1.4),
    adv(h3("Get your carport quote.", color=INK, size=27, size_m=25), mt=12, mb=9),
    adv(text("<p>Tell us where you're building and what type of carport you need. We'll "
             "contact you to talk through the details.</p>", color="#687883", size=12,
             lh=1.6), mb=22),
    quote_form,
    adv(text('<p>🔒 Free, no obligation. Your details are used to respond to your enquiry.</p>',
             color="#7C8991", size=10, lh=1.55, align="center"), mt=13),
], flex_direction="column", _element_id="quote", padding=dim(30, 30, 30, 30),
   padding_tablet=dim(24, 20, 24, 20), padding_mobile=dim(25, 19, 22, 19),
   background_background="classic", background_color=WHITE, border_radius=rad(21),
   width=cu("min(500px, calc(46% - 50px))"), width_tablet=sl(100, "%"),
   width_mobile=sl(100, "%"),
   custom_css="selector{position:relative}selector:before{content:'';position:absolute;"
              "top:0;left:22.5%;width:55%;height:4px;background:#06A5EF;"
              "border-radius:0 0 8px 8px;z-index:1}",
   **shadow("box_shadow", 0, 28, 100, 0, "rgba(0,0,0,0.35)"))

hero = section([hero_copy, quote_card], row=True, element_id="top",
               pad=(70, 83), pad_m=(47, 48), flex_justify_content="space-between",
               flex_align_items="center", flex_gap=gap(100), flex_gap_tablet=gap(33),
               min_height=sl(710), min_height_tablet=sl(0), min_height_mobile=sl(0),
               background_background="classic", background_color=NAVY,
               background_image={"url": f"{IMG_BASE}/pe6-hero.webp", "id": "",
                                 "source": "library"},
               background_size="cover", background_repeat="no-repeat",
               background_position="initial",
               background_xpos=sl(65, "%"), background_ypos=sl(42, "%"),
               background_xpos_mobile=sl(57, "%"), background_ypos_mobile=sl(0, "%"),
               background_size_mobile="initial", background_bg_width_mobile=sl(200, "%"),
               background_overlay_background="gradient",
               background_overlay_color="rgba(7,21,33,0.95)",
               background_overlay_color_stop=sl(25, "%"),
               background_overlay_color_b="rgba(7,21,33,0.58)",
               background_overlay_color_b_stop=sl(100, "%"),
               background_overlay_gradient_type="linear",
               background_overlay_gradient_angle=sl(90, "deg"),
               background_overlay_gradient_angle_mobile=sl(180, "deg"),
               background_overlay_color_stop_mobile=sl(0, "%"),
               background_overlay_color_b_stop_mobile=sl(55, "%"),
               background_overlay_opacity=sl(1))
hero["settings"]["background_overlay_color_mobile"] = "rgba(7,21,33,0.72)"
hero["settings"]["background_overlay_color_b_mobile"] = NAVY

# ================================================================ 2. PROOF RIBBON
def proof(icon, title, desc, border, border_m, pad):
    return adv(widget("icon-box",
                      selected_icon={"value": icon, "library": "fa-solid"},
                      view="stacked", shape="square", position="left",
                      primary_color=PALE, secondary_color="#028CCE",
                      icon_size=sl(18), icon_padding=sl(10.5), icon_space=sl(15),
                      icon_space_mobile=sl(9), border_radius=rad(9),
                      title_text=title, description_text=desc, title_size="div",
                      text_align="left", title_bottom_space=sl(2),
                      title_color=INK, description_color="#778690",
                      content_vertical_alignment="middle",
                      **typo(prefix="title_typography", size=13, size_m=10, weight=800,
                             lh=1.3, ls="-0.02em"),
                      **typo(prefix="description_typography", size=11, size_m=9, lh=1.45)),
               pad=pad, pad_m=(16, 10, 16, 10), border=border, border_m=border_m,
               border_color=LINE)

proofbar = section([
    proof("fas fa-home", "Supply + installation", "Coordinated from enquiry to build",
          (0, 1, 0, 0), (0, 1, 1, 0), (24, 26, 24, 0)),
    proof("fas fa-ruler-combined", "Engineered aluminium",
          "110 × 110 mm posts in standard packages", (0, 1, 0, 0), (0, 0, 1, 0),
          (24, 26, 24, 26)),
    proof("fas fa-warehouse", "Genuine COLORBOND®", "Roofing, gutters and flashings",
          (0, 1, 0, 0), (0, 1, 0, 0), (24, 26, 24, 26)),
    proof("fas fa-file-alt", "Written project quote", "Scope and inclusions explained",
          (0, 0, 0, 0), (0, 0, 0, 0), (24, 0, 24, 26)),
], bg=WHITE, pad=(0, 0), pad_m=(0, 0),
   border_border="solid", border_width=dim(0, 0, 1, 0), border_color=LINE,
   container_type="grid",
   grid_columns_grid=cu("repeat(4, 1fr)"), grid_columns_grid_tablet=cu("1fr 1fr"),
   grid_columns_grid_mobile=cu("1fr 1fr"), grid_rows_grid=cu("auto"),
   grid_rows_grid_tablet=cu("auto"), grid_rows_grid_mobile=cu("auto"), grid_gaps=gapxy(0, 0))

# ================================================================ 3. PACKAGES
FEATURES = ["Complete carport supply", "Professional installation",
            "Concrete footings (standard sites)", "Engineered aluminium beams",
            "110 × 110 mm aluminium posts", "COLORBOND® roof, gutter and flashings"]
FEAT_CSS = ("selector .elementor-icon-list-items{display:grid;grid-template-columns:1fr 1fr;"
            "gap:13px 20px}selector .elementor-icon-list-item{margin:0!important;padding:0!important}"
            "@media(max-width:380px){selector .elementor-icon-list-items{grid-template-columns:1fr}}")

def package(kind, title, dims, price, photo, alt, cta, pkg):
    label = heading(kind, color=WHITE, size=10, weight=800, lh=1, ls="0.1em",
                    transform="uppercase")
    adv(label, auto=True, bg="rgba(7,21,33,0.91)", radius=6, pad=(9, 11, 9, 11), z=2,
        _position="absolute", _offset_orientation_h="start", _offset_x=sl(18),
        _offset_orientation_v="start", _offset_y=sl(17))
    head = heading(title, tag="h3", color=INK, size=25, size_m=23, weight=800, lh=1.15,
                   ls="-0.045em", family=HEAD_F)
    price_w = text(f'<p style="text-align:right;margin:0"><span style="display:block;font-size:10px;'
                   f'letter-spacing:.1em;text-transform:uppercase;color:#83919A;font-weight:800;'
                   f'margin-bottom:3px">Starting from</span><span style="font-family:Manrope,'
                   f'sans-serif;font-size:31px;letter-spacing:-.06em;font-weight:800;color:'
                   f'#0B1C2B">{price}<span style="font-size:16px">*</span></span></p>',
                   size=31, lh=1.1)
    adv(price_w, _grid_column="custom", _grid_column_custom="2", _grid_row="custom",
        _grid_row_custom="1 / span 2")
    spec = adv(text(f"<p>{dims}<br>Freestanding · Flat roof</p>", color="#687984", size=12,
                    lh=1.6, weight=600), mt=7)
    full = {"_grid_column": "custom", "_grid_column_custom": "1 / -1"}
    feats = adv(ticks(FEATURES, color="#354653", icon_color="#008FCE", size=12, weight=400,
                      icon="fas fa-check-circle", icon_size=17, space=0),
                pad=(22, 0, 0, 0), border=(1, 0, 0, 0), border_color="#E7EDF1", mt=22, mb=25,
                custom_css=FEAT_CSS, **full)
    cta_w = adv(btn(cta, "#quote", "dark", full=True), **full)
    fine = adv(text("<p>*Standard configuration at eligible sites. Final price and conditions are "
                    "confirmed in writing.</p>", color="#788891", size=10, lh=1.6), mt=11, **full)
    inner = grid([head, price_w, spec, feats, cta_w, fine], cols="minmax(0, 1fr) auto",
                 cols_t="minmax(0, 1fr) auto", cols_m="minmax(0, 1fr) auto", rows="auto", g=(18, 0), padding=dim(27, 29, 28, 29),
                 padding_tablet=dim(25, 24, 25, 24), padding_mobile=dim(24, 22, 24, 22),
                 grid_align_items="start")
    return con([img(photo, alt, h=236, h_m=210, pos="center center"), label,
                inner],
               flex_direction="column", flex_gap=gap(0), overflow="hidden",
               background_background="classic", background_color=WHITE,
               border_border="solid", border_width=dim(1, 1, 1, 1), border_color="#E0E8ED",
               border_radius=rad(20), _element_id=f"package-{pkg}",
               **shadow("box_shadow", 0, 12, 35, 0, "rgba(9,31,45,0.04)"))

packages = section([
    section_top("No guesswork. Just clear starting prices.",
                "Start with a package.<br>Make it yours.",
                "Two popular freestanding flat-roof sizes, fully supplied and installed. Need a "
                "different size or an attached design? We'll quote that too."),
    grid([package("Single carport", "Single Carport", "2.8m W × 5.5m L × 2.7m H", "$6,690",
                  "pe6-single.webp",
                  "Charcoal aluminium carport installed over a residential side driveway",
                  "Get My Single Carport Quote ↗", "single"),
          package("Double carport", "Double Carport", "5.5m W × 5.0m L × 2.7m H", "$9,490",
                  "pe6-double.webp",
                  "Freestanding white aluminium double-width carport over a residential driveway",
                  "Get My Double Carport Quote ↗", "double")],
         cols="repeat(2, minmax(0, 1fr))", cols_m="minmax(0, 1fr)", g=(25, 25), g_m=(20, 20)),
    adv(text("<p><strong style=\"color:#394E5E\">What's included — and what might change?</strong> "
             "The advertised packages cover the stated structure, roofing, standard concrete "
             "footings and installation. Site access, ground conditions, drainage, approvals, "
             "engineering requirements or changes to size can affect the final scope and price. "
             "Your quotation will identify any additional work before you proceed.</p>",
             color="#6B7882", size=12, lh=1.7),
        mt=21, pad=(15, 17, 15, 17), bg="#EAF0F4", border=(0, 0, 0, 3),
        border_color="#9CB2C0", **{"_border_radius": dim(0, 8, 8, 0)}),
], bg=OFF, pad=(108, 108), pad_m=(70, 70), element_id="packages")

# ================================================================ 4. PROJECTS
def labelled(fname, alt, h, h_t, h_m, cap):
    w = img(fname, alt, h=h, h_t=h_t, h_m=h_m, radius=16)
    w["settings"].update({"caption_source": "custom", "caption": cap})
    return w

projects = section([
    section_top("Completed project examples", "Real carports.<br>Real finishing details.",
                "A closer look at real aluminium carport projects and finished structures. "
                "Every driveway is different — we can quote a configuration to suit yours."),
    grid([adv(img("pe6-project-1.webp",
                  "Wide engineered aluminium gable carport installed outside a residential home",
                  h=560, h_t=480, h_m=380, radius=18),
              _grid_row="custom", _grid_row_custom="1 / span 2",
              _grid_column_mobile="custom", _grid_column_custom_mobile="1 / -1",
              _grid_row_mobile="custom", _grid_row_custom_mobile="auto"),
          img("pe6-project-2.webp",
              "Dark aluminium freestanding gable carport with translucent roof panels",
              h=268, h_t=228, h_m=195, radius=18),
          img("pe6-single.webp", "Dark aluminium driveway carport beside a weatherboard home",
              h=268, h_t=228, h_m=195, radius=18)],
         cols="1.15fr .85fr", cols_t="1fr 1fr", cols_m="1fr 1fr", rows="auto auto",
         g=(25, 24), g_m=(12, 12)),
    adv(grid([kicker("A closer look at the build", mb=9),
              adv(heading("Quality you can actually see.", tag="h3", color=INK,
                          size="clamp(25px, 3vw, 34px)", weight=800, lh=1.2, ls="-0.04em",
                          family=HEAD_F)),
              adv(text("<p>Explore the aluminium beams, roof structure and finishing details in "
                       "these supplied project photographs.</p>", color=LEAD, size=14, lh=1.7),
                  width="min(380px, 100%)", align_self="end",
                  _grid_column="custom", _grid_column_custom="2", _grid_row="custom",
                  _grid_row_custom="1 / span 2", _grid_column_mobile="custom",
                  _grid_column_custom_mobile="1", _grid_row_mobile="custom",
                  _grid_row_custom_mobile="auto"),
              ], cols="minmax(0, 1fr) auto", cols_m="minmax(0, 1fr)", g=(30, 0), g_m=(0, 12),
             grid_align_items="end"), mt=40, mb=20),
    grid([labelled("pe6-detail-1.webp",
                   "Close-up of white carport roof sheets and framing with translucent skylight "
                   "panels", 320, 320, 215, "Roofing and framing details"),
          labelled("pe6-detail-2.webp",
                   "Close-up of charcoal aluminium beams and translucent roof sections",
                   320, 320, 215, "Aluminium structure and roof finish")],
         cols="1fr 1fr", cols_m="1fr 1fr", g=(19, 19), g_m=(10, 10),
         custom_css=(
             "selector figure{position:relative;margin:0}"
             "selector figcaption{position:absolute;bottom:14px;left:16px;margin:0!important;"
             "color:#fff;background:rgba(7,21,33,.82);padding:10px 14px;border-radius:8px;"
             "font-size:12px;font-weight:800;line-height:1.3}"
             "@media(max-width:700px){selector figcaption{font-size:10px;bottom:8px;left:8px;"
             "padding:7px 9px}}"
             "@media(max-width:430px){selector{--e-con-grid-template-columns:1fr!important}"
             "selector img{height:240px!important}}")),
    adv(text("<p>Photos supplied by Patio Experts. Roof type, dimensions, materials and installation "
             "requirements differ by property.</p>", color="#6D7B85", size=12, lh=1.6), mt=17),
], bg=WHITE, pad=(108, 108), pad_m=(70, 70), element_id="projects")

# ================================================================ 5. WHY (comparison)
def advantage(n, title, body, first=False):
    return adv(text(f'<p style="display:flex;gap:22px;margin:0"><span style="font-family:Manrope,'
                    f'sans-serif;font-weight:800;font-size:12px;letter-spacing:.04em;color:#60C7F8;'
                    f'min-width:28px;padding-top:5px">{n}</span><span><b style="display:block;'
                    f'font-family:Manrope,sans-serif;font-size:18px;letter-spacing:-.03em;'
                    f'color:#ffffff">{title}</b><span style="display:block;margin-top:7px">{body}'
                    f'</span></span></p>', color="#B8CBD6", size=13, size_m=12, lh=1.75),
               pad=(22, 0, 22, 0), pad_m=(18, 0, 18, 0),
               border=(1 if first else 0, 0, 1, 0), border_color="rgba(255,255,255,0.14)")

why = section([
    con([kicker("Built around your property", color="#83D8FF"),
         h2x("Not just a kit.<br>A finished carport.", color=WHITE),
         adv(lead("You shouldn't have to chase a supplier, find an installer and work out who is "
                  "responsible for what. We consider the carport and installation together, "
                  "then explain the complete scope before you commit.", color="#BECDD7"),
             mt=18),
         adv(btn("Tell Us About Your Project ↗", "#quote"), mt=27)],
        flex_direction="column", width=cu("calc(44% - 40px)"), width_tablet=sl(100, "%"),
        width_mobile=sl(100, "%")),
    con([advantage("01", "Engineered aluminium structure",
                   "Engineered beams and 110 × 110 mm posts in our advertised packages, "
                   "selected for the proposed design and conditions.", first=True),
         advantage("02", "Genuine COLORBOND® steel roofing",
                   "A properly considered roof system, including the appropriate roofing, "
                   "guttering and flashings."),
         advantage("03", "Supply and installation coordinated",
                   "One clear enquiry and quotation process for the carport and the work "
                   "required to install it."),
         advantage("04", "Written scope before you decide",
                   "We outline the proposed configuration, inclusions and any site-related "
                   "requirements in your quote.")],
        flex_direction="column", width=cu("calc(56% - 40px)"), width_tablet=sl(100, "%"),
        width_mobile=sl(100, "%")),
], bg="#061927", pad=(108, 108), pad_m=(70, 70), row=True, flex_align_items="center",
   flex_gap=gap(80), flex_gap_tablet=gap(30), element_id="why-us")

# ================================================================ 6. CLARITY
clarity = section([
    con([eyeline(), kicker("What happens to the price?"),
         adv(h2x("No awkward surprises halfway through the conversation."),
             width="min(490px, 100%)"),
         adv(lead("A starting price gets the discussion moving. A site-specific quotation tells "
                  "you what you are actually buying."), width="min(490px, 100%)", mt=18),
         adv(text("<p>Our job is to establish whether a standard package suits the property or "
                  "whether an adjusted design or installation method is required.</p>",
                  color="#476073", size=12, lh=1.7),
             mt=25, pad=(0, 0, 0, 15), border=(0, 0, 0, 3), border_color=BLUE)],
        flex_direction="column", width=cu("calc(47.5% - 33px)"), width_tablet=sl(100, "%"),
        width_mobile=sl(100, "%")),
    con([adv(h3("Your written carport quote will set out:", color=INK, size=18), mb=17),
         ticks(["The carport size, layout and materials being supplied",
                "How posts and footings are proposed to be installed",
                "Installation labour and any required additional work",
                "Any approval or site issues that need to be resolved",
                "The quoted total and the next steps to proceed"],
               color="#445765", icon_color="#078FD0", size=13, weight=400,
               icon="fas fa-arrow-right", icon_size=14, space=0),
         adv(text("<p>We will discuss your proposed project before asking you to approve any "
                  "work. Council or planning approval requirements are property-specific.</p>",
                  color="#76858F", size=12, lh=1.6),
             mt=13, pad=(15, 15, 15, 15), bg="#F5F8FA", radius=9)],
        flex_direction="column", width=cu("calc(52.5% - 33px)"), width_tablet=sl(100, "%"),
        width_mobile=sl(100, "%"), padding=dim(27, 30, 27, 30),
        padding_mobile=dim(22, 21, 22, 21), background_background="classic",
        background_color=WHITE, border_border="solid", border_width=dim(1, 1, 1, 1),
        border_color="#DCE7EC", border_radius=rad(17),
        custom_css="selector .elementor-icon-list-item{border-top:1px solid #E6EDF1;"
                   "padding:14px 0!important;align-items:flex-start!important}"
                   "selector .elementor-icon-list-icon{padding-top:4px}",
        **shadow("box_shadow", 0, 20, 65, 0, "rgba(12,49,72,0.07)")),
], bg="#EEF5F8", pad=(108, 108), pad_m=(70, 70), row=True, flex_align_items="flex-start",
   flex_gap=gap(65), flex_gap_tablet=gap(30))

# ================================================================ 7. STEPS
def step(n, title, body):
    return adv(text(f'<p style="margin:0"><span style="display:block;font:800 37px/1 Manrope,'
                    f'sans-serif;letter-spacing:-.09em;color:#B9DAE9;margin-bottom:17px">{n}.'
                    f'</span><b style="display:block;font:800 18px/1.3 Manrope,sans-serif;'
                    f'letter-spacing:-.04em;color:#0B1C2B;margin-bottom:10px">{title}</b>'
                    f'{body}</p>', color="#647783", size=13, lh=1.8),
               pad=(29, 28, 32, 28), pad_m=(22, 22, 22, 22), bg="#F7F9FA", radius=16,
               border=(3, 1, 1, 1), border_color="#E8EEF1",
               custom_css="selector{border-top-color:#06A5EF!important}")

steps = section([
    kicker("Three straightforward steps"),
    h2x("From idea to installation."),
    adv(lead("You don't need architectural plans or perfect measurements to make the first "
             "enquiry."), width="min(640px, 100%)", mt=5),
    grid([step("01", "Tell us what you need.",
               "Enter your name, mobile number and suburb. Choose single, double or custom — "
               "that's enough to start."),
          step("02", "We work through the details.",
               "We'll discuss dimensions, layout, access, site conditions and whether an "
               "attached or freestanding design is suitable."),
          step("03", "Review the quote. Then decide.",
               "You'll receive the proposed supply-and-installation scope and price. Once "
               "approved, we coordinate the next steps and scheduling.")],
         cols="repeat(3, 1fr)", cols_m="1fr", g=(22, 22), g_m=(12, 12),
         margin=dim(40, 0, 28, 0), margin_mobile=dim(28, 0, 20, 0)),
    adv(btn("Request My Free Quote ↗", "#quote", "dark"), align_self="center"),
], bg=WHITE, pad=(108, 108), pad_m=(70, 70), element_id="process")

# ================================================================ 8. FAQ
FAQ = [
    ("Does the price include professional installation?",
     "Yes. The advertised single and double packages are supply-and-installation offers, "
     "including standard concrete footings at eligible sites. Your written quotation confirms "
     "the full scope and final price for your property."),
    ("What if I need an attached or custom-sized carport?",
     "We can discuss attached, freestanding and custom-sized carport designs. Tell us your "
     "approximate measurements and location. We'll work through the available options and "
     "prepare a quotation for your requirements."),
    ("Will my carport need council approval?",
     "It depends on the property's planning controls, proposed dimensions and location. Any "
     "approval requirements should be established before work proceeds; we can discuss what "
     "needs checking during the quotation process."),
    ("How quickly could my carport be installed?",
     "Lead times depend on the design, site conditions, approvals, material availability and "
     "installation scheduling. We’ll confirm a realistic timeframe with your written quote."),
    ("Do I need exact dimensions to request a quote?",
     "No. Approximate dimensions, a suburb and a general idea of the design are fine for an "
     "initial enquiry. We can then discuss any extra measurements, photos or site checks needed "
     "for an accurate quotation."),
]
faq_widget = widget(
    "accordion",
    tabs=[{"tab_title": q, "tab_content": f'<p style="margin:0">{a}</p>', "_id": eid()}
          for q, a in FAQ],
    selected_icon={"value": "fas fa-plus", "library": "fa-solid"},
    selected_active_icon={"value": "fas fa-minus", "library": "fa-solid"},
    title_html_tag="div", faq_schema="yes", icon_align="right",
    border_width=sl(1), border_color="#D8E3E9",
    title_background="#FFFFFF00", title_color=INK, tab_active_color=INK,
    icon_color=KICK, icon_active_color=KICK, icon_space=sl(20),
    content_background_color="#FFFFFF00", content_color="#657684",
    title_padding=dim(22, 2, 22, 2), content_padding=dim(0, 35, 22, 2),
    **typo(prefix="title_typography", size=14, size_m=13, weight=800, lh=1.5),
    **typo(prefix="content_typography", size=13, weight=400, lh=1.85),
    custom_css="selector .elementor-accordion-item{border-width:0 0 1px!important}"
               "selector .elementor-accordion-item:first-child{border-top-width:1px!important}"
               "selector .elementor-tab-content{border-top:0!important}")

faq = section([
    con([eyeline(), kicker("Answers before you enquire"),
         h2x("A few things worth knowing.", size="clamp(32px, 3.6vw, 44px)", size_m=34),
         adv(text("<p>Still have a question about design, price or approval requirements? Send an "
                  "enquiry or call and speak with the team.</p>", color="#687782", size=14,
                  lh=1.8), mt=16),
         adv(btn(f"Call {PHONE} ↗", TEL, "dark"), mt=20)],
        flex_direction="column", width=cu("calc(36% - 40px)"), width_tablet=sl(100, "%"),
        width_mobile=sl(100, "%")),
    adv(faq_widget, width="calc(64% - 40px)", width_t="100%", width_m="100%"),
], bg=OFF, pad=(108, 108), pad_m=(70, 70), row=True, flex_align_items="flex-start",
   flex_gap=gap(80), flex_gap_tablet=gap(22), element_id="faqs")

# ================================================================ 9. LAST CTA
last_cta = section([
    con([kicker("Let's talk about your space", color="#8BDDFF", mb=10),
         heading("Ready to get your carport sorted?", tag="h2", color=WHITE,
                 size="clamp(27px, 3.5vw, 44px)", weight=800, lh=1.2, ls="-0.052em",
                 family=HEAD_F),
         adv(text("<p>Start with a free, no-obligation enquiry — we'll take it from there.</p>",
                  color="#B9CBD6", size=14, lh=1.7), mt=10)],
        flex_direction="column", _flex_size="grow", width=cu("auto"),
        width_tablet=sl(100, "%"), width_mobile=sl(100, "%")),
    adv(btn("Get My Free Quote ↗", "#quote", full_m=True), width_m="100%"),
    adv(btn(f"Call {PHONE}", TEL, "outline", full_m=True), width_m="100%"),
], bg=NAVY, pad=(65, 65), pad_m=(54, 69), row=True, flex_align_items="center",
   flex_gap=gap(12), flex_wrap="wrap", flex_direction_tablet="row",
   flex_direction_mobile="row",
   custom_css="@media(max-width:1024px){selector>.e-con-inner>.e-con{margin-bottom:12px}}")

# ================================================================ 10. FOOTER
footer = section([
    img("pe6-logo.webp", "Patio Experts", width=190, width_m=170),
    adv(text(f'<p style="text-align:right;margin:0"><span style="display:block;font-size:12px;'
             f'letter-spacing:.06em">QUESTIONS OR READY TO TALK?</span><a href="{TEL}" '
             f'style="display:block;color:#ffffff;font-weight:800;font-size:20px;margin:9px 0">'
             f'{PHONE}</a><span style="font-size:12px">Patio Experts Pty Ltd</span></p>',
             color="#A8BDC9", size=12, lh=1.4),
        _grid_column="custom", _grid_column_custom="2", _grid_row="custom",
        _grid_row_custom="1 / span 2", _grid_column_mobile="custom",
        _grid_column_custom_mobile="1", _grid_row_mobile="custom",
        _grid_row_custom_mobile="auto", align_self="start",
        custom_css="@media(max-width:680px){selector p{text-align:left!important}}"),
    adv(text("<p>Engineered aluminium carports supplied and professionally installed throughout "
             "Sydney and the Blue Mountains.</p>", color="#A8BDC9", size=12, lh=1.7),
        width="min(360px, 100%)", mt=12),
    adv(text("<p>© 2026 Patio Experts Pty Ltd. All rights reserved.</p>", color="#8CA2B0",
             size=11, lh=1.7),
        pad=(22, 0, 0, 0), pad_m=(18, 0, 0, 0), border=(1, 0, 0, 0),
        border_color="rgba(255,255,255,0.13)", mt=29,
        _grid_column="custom", _grid_column_custom="1 / -1",
        _grid_column_mobile="custom", _grid_column_custom_mobile="1"),
], bg="#06131E", pad=(42, 29), pad_m=(35, 95), html_tag="footer",
   container_type="grid", grid_columns_grid=cu("minmax(0, 1fr) auto"),
   grid_columns_grid_tablet=cu("minmax(0, 1fr) auto"), grid_columns_grid_mobile=cu("1fr"),
   grid_rows_grid=cu("auto"), grid_rows_grid_tablet=cu("auto"),
   grid_rows_grid_mobile=cu("auto"), grid_gaps=gapxy(45, 0), grid_gaps_mobile=gapxy(0, 18))

# ================================================================ 11. MOBILE BAR
mobile_bar = con([
    adv(btn("Call Now", TEL, "outline", full=True), width="calc(40% - 4px)"),
    adv(btn("Get My Free Quote ↗", "#quote", full=True), width="calc(60% - 4px)"),
], position="fixed", _offset_orientation_h="start", _offset_x=sl(0),
   _offset_orientation_v="end", _offset_y_end=sl(0), width=sl(100, "%"), z_index=50,
   flex_direction="row", flex_wrap="nowrap", flex_gap=gap(8), flex_align_items="center",
   padding=dim(10, 16, 10, 16), background_background="classic",
   background_color="rgba(7,21,33,0.97)", border_border="solid",
   border_width=dim(1, 0, 0, 0), border_color="rgba(255,255,255,0.18)",
   hide_desktop="hidden-desktop", hide_tablet="hidden-tablet",
   **shadow("box_shadow", 0, -10, 35, 0, "rgba(0,0,0,0.2)"))

# ================================================================ assemble
content = [topline, header, hero, proofbar, packages, projects, why, clarity, steps, faq,
           last_cta, footer, mobile_bar]
for c in content:
    if c is not header:                     # overflow hidden would break the sticky header
        c["settings"].setdefault("overflow", "hidden")

template = {"version": "0.4", "title": "Patio Experts — Carport Supply & Installation (landing 6)",
            "type": "page", "content": content,
            "page_settings": {"template": "elementor_canvas", "hide_title": "yes"}}

def stats(els):
    c = w = single = depth = 0
    def walk(es, cd):
        nonlocal c, w, single, depth
        for e in es:
            if e["elType"] == "container":
                c += 1; cd2 = cd + 1
                if len(e.get("elements", [])) == 1: single += 1
            else:
                w += 1; cd2 = cd
            depth = max(depth, cd2)
            walk(e.get("elements", []), cd2)
    walk(els, 0)
    return c, w, single, depth

out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                          "patio-experts-landing-6.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(template, f, ensure_ascii=False, separators=(",", ":"))
c, w, single, depth = stats(content)
print(f"wrote {out}: {c} containers, {w} widgets, {single} single-child containers, "
      f"max {depth} containers stacked")
