#!/usr/bin/env python3
"""Generates index.html and the work-*.html case study pages.

    python3 build/build.py            # writes the site pages into the repo root

Edit the text in build/content.py, then run this again. No dependencies.
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jerichotinimbang.com"
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Instrument+Serif:ital@0;1&display=swap"

e = html.escape

I = {
    "ne": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 11.5l7-7M5.5 4.5h6v6"/></svg>',
    "left": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>',
    "right": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>',
    "down": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 2.5v8M4.5 7.5L8 11l3.5-3.5M3 13.5h10"/></svg>',
    "sun": '<svg class="sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1M11.5 11.5l1.1 1.1M3.4 12.6l1.1-1.1M11.5 4.5l1.1-1.1"/></svg>',
    "moon": '<svg class="moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 9.6A5.6 5.6 0 0 1 6.4 2.5a5.6 5.6 0 1 0 7.1 7.1z"/></svg>',
    "play": '<svg viewBox="0 0 12 12" fill="currentColor" aria-hidden="true"><path d="M2.5 1.2v9.6L10.5 6z"/></svg>',
    "info": '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="9" r="7"/><path d="M9 8.2v4.3M9 5.6v.1"/></svg>',
    "in": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M3.6 5.9H1.5v8.6h2.1zM2.55 1.5a1.25 1.25 0 1 0 0 2.5 1.25 1.25 0 0 0 0-2.5zM14.5 9.3c0-2.2-1.2-3.6-3.1-3.6-1 0-1.8.5-2.2 1.2V5.9h-2v8.6h2.1V9.9c0-1.1.6-1.8 1.5-1.8s1.5.6 1.5 1.8v4.6h2.2z"/></svg>',
    "ig": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="3.6"/><circle cx="8" cy="8" r="2.8"/><circle cx="11.6" cy="4.4" r=".6" fill="currentColor" stroke="none"/></svg>',
    "gh": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 1.2a6.8 6.8 0 0 0-2.15 13.25c.34.06.46-.15.46-.33v-1.2c-1.9.42-2.3-.8-2.3-.8-.3-.8-.76-1-.76-1-.62-.43.05-.42.05-.42.69.05 1.05.7 1.05.7.6 1.05 1.6.75 2 .57.06-.44.24-.75.43-.92-1.5-.17-3.1-.76-3.1-3.37 0-.74.27-1.35.7-1.83-.07-.17-.3-.86.07-1.8 0 0 .57-.18 1.87.7a6.5 6.5 0 0 1 3.4 0c1.3-.88 1.87-.7 1.87-.7.37.94.14 1.63.07 1.8.44.48.7 1.09.7 1.83 0 2.62-1.6 3.2-3.11 3.37.24.21.46.62.46 1.26v1.86c0 .18.12.4.47.33A6.8 6.8 0 0 0 8 1.2z"/></svg>',
    "mail": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="1.8" y="3.2" width="12.4" height="9.6" rx="2"/><path d="M2.4 4.6L8 8.8l5.6-4.2"/></svg>',
    "pin": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 25s8-7 8-13a8 8 0 1 0-16 0c0 6 8 13 8 13z"/><circle cx="14" cy="12" r="3"/></svg>',
    "cap": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l11-5 11 5-11 5z"/><path d="M8 13.5V19c2 2 10 2 12 0v-5.5M25 11v6"/></svg>',
    "globe": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><path d="M4 14h20M14 4c3 3 4 6.500 4 10s-1 7-4 10c-3-3-4-6.500-4-10s1-7 4-10z"/></svg>',
    "compass": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><path d="M18 10l-2.300 5.700L10 18l2.300-5.700z"/></svg>',
    "shape": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="11" height="11" rx="2.500"/><circle cx="18" cy="18" r="6"/></svg>',
    "window": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.500" y="5" width="21" height="18" rx="3"/><path d="M3.500 10h21M7 7.500h.1M10 7.500h.1"/></svg>',
    "target": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><circle cx="14" cy="14" r="5.500"/><circle cx="14" cy="14" r="1" fill="currentColor"/></svg>',
    "loop": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 9a9 9 0 0 0-16 3M6 19a9 9 0 0 0 16-3"/><path d="M22 4v5h-5M6 24v-5h5"/></svg>',
    "bars": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M5 23V14M11.500 23V5M18 23v-7M24 23V10"/></svg>',
}

MARKS = {
    "mh": '<svg viewBox="0 0 24 16" aria-hidden="true"><rect x=".75" y=".75" width="22.5" height="14.5" fill="none" stroke="#FCFCFA" stroke-width="1.5"/><rect x="1.5" y="8" width="9.5" height="6.5" fill="#FCFCFA"/><rect x="17.5" y="3.5" width="1.6" height="1.6" fill="#D33A1A"/></svg>',
    "windward": '<svg viewBox="0 0 49 40" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="M0 0h8.6L17 27 25.400 0H34L22 40H12zM15 0h8.600L32 27 40.400 0H49L37 40H27z"/></svg>',
    "amber": '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><defs><linearGradient id="am-g" x1="14" y1="8" x2="50" y2="60" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F2A93B"/><stop offset="1" stop-color="#C96F15"/></linearGradient></defs><path fill-rule="evenodd" clip-rule="evenodd" d="M9 60V31C9 18.300 19.300 8 32 8s23 10.300 23 23v29h-9.500V31c0-7.500-6-13.500-13.500-13.500S18.500 23.500 18.500 31v29H9Z" fill="url(#am-g)"/><circle cx="32" cy="33" r="7.500" fill="url(#am-g)"/></svg>',
}


# Tool and company logos, monochrome shapes from the Simple Icons set (CC0). Trademarks belong to their owners.
LOGOS = {
    "wise": {
        "title": "Wise",
        "hex": "9FE870",
        "path": "M6.488 7.469 0 15.05h11.585l1.301-3.576H7.922l3.033-3.507.01-.092L8.993 4.48h8.873l-6.878 18.925h4.706L24 .595H2.543l3.945 6.874Z"
    },
    "figma": {
        "title": "Figma",
        "hex": "F24E1E",
        "path": "M15.852 8.981h-4.588V0h4.588c2.476 0 4.49 2.014 4.49 4.49s-2.014 4.491-4.49 4.491zM12.735 7.51h3.117c1.665 0 3.019-1.355 3.019-3.019s-1.355-3.019-3.019-3.019h-3.117V7.51zm0 1.471H8.148c-2.476 0-4.49-2.014-4.49-4.49S5.672 0 8.148 0h4.588v8.981zm-4.587-7.51c-1.665 0-3.019 1.355-3.019 3.019s1.354 3.02 3.019 3.02h3.117V1.471H8.148zm4.587 15.019H8.148c-2.476 0-4.49-2.014-4.49-4.49s2.014-4.49 4.49-4.49h4.588v8.98zM8.148 8.981c-1.665 0-3.019 1.355-3.019 3.019s1.355 3.019 3.019 3.019h3.117V8.981H8.148zM8.172 24c-2.489 0-4.515-2.014-4.515-4.49s2.014-4.49 4.49-4.49h4.588v4.441c0 2.503-2.047 4.539-4.563 4.539zm-.024-7.51a3.023 3.023 0 0 0-3.019 3.019c0 1.665 1.365 3.019 3.044 3.019 1.705 0 3.093-1.376 3.093-3.068v-2.97H8.148zm7.704 0h-.098c-2.476 0-4.49-2.014-4.49-4.49s2.014-4.49 4.49-4.49h.098c2.476 0 4.49 2.014 4.49 4.49s-2.014 4.49-4.49 4.49zm-.097-7.509c-1.665 0-3.019 1.355-3.019 3.019s1.355 3.019 3.019 3.019h.098c1.665 0 3.019-1.355 3.019-3.019s-1.355-3.019-3.019-3.019h-.098z"
    },
    "framer": {
        "title": "Framer",
        "hex": "0055FF",
        "path": "M4 0h16v8h-8zM4 8h8l8 8H4zM4 16h8v8z"
    },
    "googleads": {
        "title": "Google Ads",
        "hex": "4285F4",
        "path": "M3.9998 22.9291C1.7908 22.9291 0 21.1383 0 18.9293s1.7908-3.9998 3.9998-3.9998 3.9998 1.7908 3.9998 3.9998-1.7908 3.9998-3.9998 3.9998zm19.4643-6.0004L15.4632 3.072C14.3586 1.1587 11.9121.5028 9.9988 1.6074S7.4295 5.1585 8.5341 7.0718l8.0009 13.8567c1.1046 1.9133 3.5511 2.5679 5.4644 1.4646 1.9134-1.1046 2.568-3.5511 1.4647-5.4644zM7.5137 4.8438L1.5645 15.1484A4.5 4.5 0 0 1 4 14.4297c2.5597-.0075 4.6248 2.1585 4.4941 4.7148l3.2168-5.5723-3.6094-6.25c-.4499-.7793-.6322-1.6394-.5878-2.4784z"
    },
    "meta": {
        "title": "Meta",
        "hex": "0467DF",
        "path": "M6.915 4.03c-1.968 0-3.683 1.28-4.871 3.113C.704 9.208 0 11.883 0 14.449c0 .706.07 1.369.21 1.973a6.624 6.624 0 0 0 .265.86 5.297 5.297 0 0 0 .371.761c.696 1.159 1.818 1.927 3.593 1.927 1.497 0 2.633-.671 3.965-2.444.76-1.012 1.144-1.626 2.663-4.32l.756-1.339.186-.325c.061.1.121.196.183.3l2.152 3.595c.724 1.21 1.665 2.556 2.47 3.314 1.046.987 1.992 1.22 3.06 1.22 1.075 0 1.876-.355 2.455-.843a3.743 3.743 0 0 0 .81-.973c.542-.939.861-2.127.861-3.745 0-2.72-.681-5.357-2.084-7.45-1.282-1.912-2.957-2.93-4.716-2.93-1.047 0-2.088.467-3.053 1.308-.652.57-1.257 1.29-1.82 2.05-.69-.875-1.335-1.547-1.958-2.056-1.182-.966-2.315-1.303-3.454-1.303zm10.16 2.053c1.147 0 2.188.758 2.992 1.999 1.132 1.748 1.647 4.195 1.647 6.4 0 1.548-.368 2.9-1.839 2.9-.58 0-1.027-.23-1.664-1.004-.496-.601-1.343-1.878-2.832-4.358l-.617-1.028a44.908 44.908 0 0 0-1.255-1.98c.07-.109.141-.224.211-.327 1.12-1.667 2.118-2.602 3.358-2.602zm-10.201.553c1.265 0 2.058.791 2.675 1.446.307.327.737.871 1.234 1.579l-1.02 1.566c-.757 1.163-1.882 3.017-2.837 4.338-1.191 1.649-1.81 1.817-2.486 1.817-.524 0-1.038-.237-1.383-.794-.263-.426-.464-1.13-.464-2.046 0-2.221.63-4.535 1.66-6.088.454-.687.964-1.226 1.533-1.533a2.264 2.264 0 0 1 1.088-.285z"
    },
    "tiktok": {
        "title": "TikTok",
        "hex": "000000",
        "path": "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"
    },
    "databricks": {
        "title": "Databricks",
        "hex": "FF3621",
        "path": "M.95 14.184L12 20.403l9.919-5.55v2.21L12 22.662l-10.484-5.96-.565.308v.77L12 24l11.05-6.218v-4.317l-.515-.309L12 19.118l-9.867-5.653v-2.21L12 16.805l11.05-6.218V6.32l-.515-.308L12 11.974 2.647 6.681 12 1.388l7.76 4.368.668-.411v-.566L12 0 .95 6.27v.72L12 13.207l9.919-5.55v2.26L12 15.52 1.516 9.56l-.565.308Z"
    },
    "ga": {
        "title": "Google Analytics",
        "hex": "E37400",
        "path": "M22.84 2.9982v17.9987c.0086 1.6473-1.3197 2.9897-2.967 2.9984a2.9808 2.9808 0 01-.3677-.0208c-1.528-.226-2.6477-1.5558-2.6105-3.1V3.1204c-.0369-1.5458 1.0856-2.8762 2.6157-3.1 1.6361-.1915 3.1178.9796 3.3093 2.6158.014.1201.0208.241.0202.3619zM4.1326 18.0548c-1.6417 0-2.9726 1.331-2.9726 2.9726C1.16 22.6691 2.4909 24 4.1326 24s2.9726-1.3309 2.9726-2.9726-1.331-2.9726-2.9726-2.9726zm7.8728-9.0098c-.0171 0-.0342 0-.0513.0003-1.6495.0904-2.9293 1.474-2.891 3.1256v7.9846c0 2.167.9535 3.4825 2.3505 3.763 1.6118.3266 3.1832-.7152 3.5098-2.327.04-.1974.06-.3983.0593-.5998v-8.9585c.003-1.6474-1.33-2.9852-2.9773-2.9882z"
    },
    "wordpress": {
        "title": "WordPress",
        "hex": "21759B",
        "path": "M21.469 6.825c.84 1.537 1.318 3.3 1.318 5.175 0 3.979-2.156 7.456-5.363 9.325l3.295-9.527c.615-1.54.82-2.771.82-3.864 0-.405-.026-.78-.07-1.11m-7.981.105c.647-.03 1.232-.105 1.232-.105.582-.075.514-.93-.067-.899 0 0-1.755.135-2.88.135-1.064 0-2.85-.15-2.85-.15-.585-.03-.661.855-.075.885 0 0 .54.061 1.125.09l1.68 4.605-2.37 7.08L5.354 6.9c.649-.03 1.234-.1 1.234-.1.585-.075.516-.93-.065-.896 0 0-1.746.138-2.874.138-.2 0-.438-.008-.69-.015C4.911 3.15 8.235 1.215 12 1.215c2.809 0 5.365 1.072 7.286 2.833-.046-.003-.091-.009-.141-.009-1.06 0-1.812.923-1.812 1.914 0 .89.513 1.643 1.06 2.531.411.72.89 1.643.89 2.977 0 .915-.354 1.994-.821 3.479l-1.075 3.585-3.9-11.61.001.014zM12 22.784c-1.059 0-2.081-.153-3.048-.437l3.237-9.406 3.315 9.087c.024.053.05.101.078.149-1.12.393-2.325.609-3.582.609M1.211 12c0-1.564.336-3.05.935-4.39L7.29 21.709C3.694 19.96 1.212 16.271 1.211 12M12 0C5.385 0 0 5.385 0 12s5.385 12 12 12 12-5.385 12-12S18.615 0 12 0"
    },
    "wix": {
        "title": "Wix",
        "hex": "0C6EFC",
        "path": "m0 7.354 2.113 9.292h.801a1.54 1.54 0 0 0 1.506-1.218l1.351-6.34a.171.171 0 0 1 .167-.137c.08 0 .15.058.167.137l1.352 6.34a1.54 1.54 0 0 0 1.506 1.218h.805l2.113-9.292h-.565c-.62 0-1.159.43-1.296 1.035l-1.26 5.545-1.106-5.176a1.76 1.76 0 0 0-2.19-1.324c-.639.176-1.113.716-1.251 1.365l-1.094 5.127-1.26-5.537A1.33 1.33 0 0 0 .563 7.354H0zm13.992 0a.951.951 0 0 0-.951.95v8.342h.635a.952.952 0 0 0 .951-.95V7.353h-.635zm1.778 0 3.158 4.66-3.14 4.632h1.325c.368 0 .712-.181.918-.486l1.756-2.59a.12.12 0 0 1 .197 0l1.754 2.59c.206.305.55.486.918.486h1.326l-3.14-4.632L24 7.354h-1.326c-.368 0-.712.181-.918.486l-1.772 2.617a.12.12 0 0 1-.197 0L18.014 7.84a1.108 1.108 0 0 0-.918-.486H15.77z"
    }
}


def logo(name: str) -> str:
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{LOGOS[name]["path"]}"/></svg>'



# Small illustrated icons for the fact cards, drawn for this site.
PICS = {
    "hu": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="13.4" fill="#ce2939"/><rect y="13.3" width="40" height="13.4" fill="#fff"/><rect y="26.6" width="40" height="13.4" fill="#477050"/><path d="M20 32s8.500-7.200 8.500-13.500a8.500 8.500 0 1 0-17 0C11.500 24.800 20 32 20 32z" fill="#1a1a1a"/><circle cx="20" cy="18.500" r="3.400" fill="#fff"/></svg>',
    "chip": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" fill="#8a56ff"/><g stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M15 6v5M20 6v5M25 6v5M15 29v5M20 29v5M25 29v5M6 15h5M6 20h5M6 25h5M29 15h5M29 20h5M29 25h5"/></g><rect x="11" y="11" width="18" height="18" rx="4" fill="#fff"/><rect x="16" y="16" width="8" height="8" rx="2" fill="#ffc233"/></svg>',
    "talk": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" fill="#0449ff"/><path d="M8 8h24a3 3 0 0 1 3 3v14a3 3 0 0 1-3 3H20l-7.500 6.500V28H8a3 3 0 0 1-3-3V11a3 3 0 0 1 3-3z" fill="#fff"/><circle cx="20" cy="18" r="4" fill="#ffc233"/><g stroke="#ffc233" stroke-width="1.8" stroke-linecap="round"><path d="M20 10.800v1.600M20 23.600v1.600M12.800 18h1.600M25.600 18h1.600M14.900 12.900l1.100 1.100M24 22l1.100 1.100M14.900 23.100l1.100-1.100M24 14l1.100-1.100"/></g></svg>',
    "tool": '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" fill="#ff0033"/><path d="M10.500 29.500l2-7.500L26 8.500l5.500 5.500L18 27.500z" fill="#fff"/><path d="M10.500 29.500l2-7.500 5.500 5.500z" fill="#1a1a1a"/><path d="M29.500 22l1.400 3.600 3.600 1.400-3.600 1.400-1.400 3.600-1.400-3.600-3.600-1.400 3.600-1.400z" fill="#ffc233"/><path d="M10 6l1 2.500 2.500 1-2.500 1L10 13l-1-2.500-2.500-1 2.500-1z" fill="#ffc233"/></svg>',
}


def phone_frame(img: str, alt: str, bar: str = "#fff", eager: bool = False) -> str:
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<span class="phone" style="--sb:{bar}"><span class="phone-screen"><span class="phone-sb" aria-hidden="true"><i></i></span>'
        f'<img src="assets/img/work/{img}" alt="{e(alt)}" width="780" height="1712" {load}></span></span>'
    )


DIMS = {"windward-p": (1600, 1000), "cerca-p": (1600, 1131), "mh-p": (1600, 1131), "site-ph": (780, 1712), "site-m": (780, 1560), "site": (1600, 1000)}


def dims(name: str) -> tuple[int, int]:
    for k, v in DIMS.items():
        if k in name:
            return v
    return (1600, 1000)


# ---------- brand: the signature and the elements (drawn in brand/src, documented in the brand book) ----------
import json  # noqa: E402
import hashlib  # noqa: E402


def _ver(rel: str) -> str:
    """Short content hash: the URL changes whenever the file does, so browsers cannot pair new pages with an old cached copy."""
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:10]


CSS_URL = "assets/css/site.css?v=" + _ver("assets/css/site.css")
JS_URL = "assets/js/site.js?v=" + _ver("assets/js/site.js")

_ELS = {it["name"]: it["file"] for it in json.loads((ROOT / "brand/elements/elements.json").read_text(encoding="utf-8"))}
# circle = brand, square = web, triangle = ads, quarter = data. Always in this order.
SHAPES = {
    "brand": '<svg class="sg" width="16" height="16" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="11" fill="#ff0033"/></svg>',
    "web": '<svg class="sg" width="16" height="16" viewBox="0 0 22 22" aria-hidden="true"><rect width="22" height="22" fill="#0449ff"/></svg>',
    "ads": '<svg class="sg" width="16" height="16" viewBox="0 0 22 22" aria-hidden="true"><polygon points="11,0 22,22 0,22" fill="#1fbf5f"/></svg>',
    "data": '<svg class="sg" width="16" height="16" viewBox="0 0 22 22" aria-hidden="true"><path d="M0 22V0a22 22 0 0 1 22 22Z" fill="#8a56ff"/></svg>',
}
SIG = '<span class="sig" aria-hidden="true">' + "".join(SHAPES.values()) + "</span>"
PSHAPE = {"brand": SHAPES["brand"], "build": SHAPES["web"], "grow": SHAPES["ads"] + SHAPES["data"]}
NOTE_ELS = {"chip": ("Code", "#d6e0ff"), "talk": ("Conversation", "#ffe0ee"), "tool": ("Idea", "#fff0c7")}


def element(name: str) -> str:
    svg = (ROOT / "brand/elements/svg" / _ELS[name]).read_text(encoding="utf-8")
    return svg.replace(' width="240" height="240"', ' width="96" height="96" aria-hidden="true" focusable="false"', 1)


def bel(name: str, x: float = 0, y: float = 0, w: int = 96, drift: float = .2, spin: float = 10, rot: float = 0, small: int = 44) -> str:
    """One brand element. x and y are percentages of its zone and w its width in px on a wide screen.
    drift is how far it travels as the page scrolls, spin how far it turns. small is its width on phones, 0 leaves it out there."""
    return (
        f'<span class="bel{"" if small else " wide"}" style="--x:{x}%;--y:{y}%;--w:{w}px;--wv:{w / 14.4:.2f}vw;--ws:{small}px;--r:{rot}deg" '
        f'data-drift="{drift}" data-spin="{spin}" data-r="{rot}">{element(name)}</span>'
    )


def bels(*items: str, flow: bool = False) -> str:
    return f'<div class="bels{" flow" if flow else ""}" aria-hidden="true">{"".join(items)}</div>'


INTRO = (
    '<div class="intro" aria-hidden="true" hidden><i class="intro-bg"></i>'
    f'<div class="intro-stage"><span class="intro-sig">{"".join(SHAPES.values())}</span><span class="intro-name">Jericho Tinimbang</span></div></div>\n'
)
# the intro only plays when the home page is opened at the top, and never for people who ask for less motion
INTRO_JS = (
    "if(!location.hash&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var d=document.documentElement;d.classList.add('intro-on');window.__intro=performance.now();"
    "setTimeout(function(){d.classList.remove('intro-on','intro-go','intro-land')},9000)}"
)


# ---------- shared chrome ----------
PERSON_ID = f"{SITE}/#person"
SKILLS = ["Brand strategy", "Brand identity", "Web design", "Paid media", "CRM and lifecycle marketing", "Marketing analytics", "SQL"]


def plain(s: str) -> str:
    """Page copy (may hold tags and entities) as plain text for metadata."""
    import re

    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def jsonld(*nodes: dict) -> str:
    data = {"@context": "https://schema.org", "@graph": list(nodes)}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n"


def person_node(full: bool = False) -> dict:
    node = {"@type": "Person", "@id": PERSON_ID, "name": "Jericho Tinimbang", "url": f"{SITE}/"}
    if full:
        node.update({
            "alternateName": "Jericho Carlo Tinimbang", "jobTitle": "Full-stack Marketer", "description": C.HOME_DESC,
            "image": f"{SITE}/assets/img/avatar.webp",
            "address": {"@type": "PostalAddress", "addressLocality": "Budapest", "addressCountry": "HU"},
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "San Sebastian College Recoletos de Cavite"},
            "knowsAbout": SKILLS, "knowsLanguage": ["en", "fil"], "sameAs": [C.LINKEDIN, C.INSTAGRAM, C.GITHUB],
        })
    return node


def article_ld(name: str, headline: str, desc: str, path: str, og: str, about: str) -> str:
    url = f"{SITE}/{path}"
    return jsonld(
        {"@type": "Article", "@id": f"{url}#article", "headline": headline[:110], "name": name, "description": desc, "url": url, "mainEntityOfPage": url,
         "image": f"{SITE}/{og}", "inLanguage": "en", "about": about, "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Jericho Tinimbang", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]},
        person_node(),
    )


def head(title: str, desc: str, path: str, og: str = "og-image.png", intro: bool = False, ld: str = "", kind: str = "website", index: bool = True, base: str = "") -> str:
    url = f"{SITE}/{path}" if path != "index.html" else f"{SITE}/"
    robots = "index, follow, max-image-preview:large, max-snippet:-1" if index else "noindex, follow"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{base}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Jericho Tinimbang">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Jericho Tinimbang">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/{og}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{CSS_URL}">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('jt-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}{INTRO_JS if intro else ''}</script>
{ld}</head>
<body>
"""


def nav(home: bool) -> str:
    p = "" if home else "index.html"
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <nav class="nav-in" aria-label="Main">
    <a class="nav-brand" href="{p or '#top'}"><img src="assets/img/portrait-card.webp" alt="" width="60" height="60"><span>Jericho Tinimbang</span></a>
    <div class="nav-links">
      <a href="{p}#work">Work</a>
      <a class="opt" href="{p}#about">About</a>
      <a class="opt" href="{p}#craft">Craft</a>
      <a href="{p}#experience">R&eacute;sum&eacute;</a>
      <a href="blog.html">Blog</a>
      <a href="{p}#contact">Contact</a>
    </div>
    <button class="theme" type="button" aria-label="Switch between light and dark">{I['sun']}{I['moon']}</button>
  </nav>
</header>
"""


def footer() -> str:
    return f"""<footer class="foot wrap">
  <div class="foot-pill rv">
    <div class="foot-top">
      <a class="foot-brand" href="index.html" aria-label="Jericho Tinimbang, home">{SIG}<span>Jericho Tinimbang</span></a>
      <span class="foot-links">
        <a href="{C.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{C.INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
        <a href="{C.GITHUB}" target="_blank" rel="noopener">GitHub</a>
        <a href="{C.RESUME}">R&eacute;sum&eacute;</a>
      </span>
    </div>
    <div class="foot-base">
      <span><span aria-hidden="true">&#127469;&#127482;</span> <span class="muted">Remotely crafted from Budapest.</span></span>
      <span class="muted">&copy; 2026 Jericho Tinimbang</span>
    </div>
  </div>
</footer>
<script src="{JS_URL}" defer></script>
</body>
</html>
"""


# ---------- small builders ----------
def chips(items, cls="") -> str:
    out = []
    for it in items:
        c, label = (it if isinstance(it, tuple) else ("", it))
        out.append(f'<span class="chip {c}">{label}</span>')
    return f'<div class="chips {cls}">' + "".join(out) + "</div>"


def browser(img: str, alt: str, url: str, dark: bool = False, eager: bool = False, href: str = "") -> str:
    w, h = dims(img)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    tag, attrs = ("a", f' href="{href}"') if href else ("div", "")
    return (
        f'<{tag} class="browser{" is-dark" if dark else ""}"{attrs}>'
        f'<span class="browser-bar"><span class="lights" aria-hidden="true"><i></i><i></i><i></i></span><span class="browser-url">{e(url)}</span></span>'
        f'<span class="browser-shot"><img src="assets/img/work/{img}" alt="{e(alt)}" width="{w}" height="{h}" {load}></span></{tag}>'
    )


def shot(img: str, cap: str, full: bool = False) -> str:
    w, h = dims(img)
    return (
        f'<button type="button" class="shot rv{" full" if full else ""}" data-lb="assets/img/work/{img}" data-cap="{e(cap)}">'
        f'<img src="assets/img/work/{img}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button>'
    )


def gallery(items) -> str:
    out = []
    for it in items:
        img, cap = it[0], it[1]
        out.append(shot(img, cap, full=len(it) > 2 and it[2]))
    return '<div class="gallery">' + "".join(out) + "</div>"


def phone(img: str, cap: str, bar: str = "#fff") -> str:
    return f'<button type="button" class="phone-fig rv" data-lb="assets/img/work/{img}" data-cap="{e(cap)}">{phone_frame(img, cap, bar)}</button>'


def P(*paras) -> str:
    return "".join(f'<p class="rv">{p}</p>' for p in paras)


def UL(items) -> str:
    return '<ul class="rv">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def pull(text: str, src: str = "") -> str:
    s = f"<small>{src}</small>" if src else ""
    return f'<p class="pull rv">{text}{s}</p>'


def ladder(items) -> str:
    return '<ol class="ladder rv">' + "".join(f"<li><div><b>{a}</b> <span>{b}</span></div></li>" for a, b in items) + "</ol>"


def swatches(items) -> str:
    out = []
    for name, hx, ink in items:
        out.append(f'<div style="background:{hx};color:{ink}"><b>{name}</b><span>{hx}</span></div>')
    return '<div class="swatches rv" role="img" aria-label="Colour palette">' + "".join(out) + "</div>"


def note(text: str) -> str:
    return f'<div class="note rv">{I["info"]}<p>{text}</p></div>'


def code(text: str) -> str:
    return f'<pre class="code rv" tabindex="0"><code>{text}</code></pre>'


def bars(rows) -> str:
    out = []
    for label, before, after, wb, wa in rows:
        out.append(
            f'<div class="bar-row"><div class="lab"><span>{label}</span><span class="num"><span class="muted">{before}</span> &rarr; <b>{after}</b></span></div>'
            f'<div class="bar"><i style="--w:{wb}%"></i></div><div class="bar"><i class="now" style="--w:{wa}%"></i></div></div>'
        )
    return '<div class="bars rv">' + "".join(out) + '<p class="tiny muted">Grey is before, blue is after.</p></div>'


BLOCKS = {"p": P, "ul": UL, "pull": pull, "ladder": ladder, "swatches": swatches, "note": note, "gallery": gallery, "phone": phone, "code": code, "bars": bars}


def render_blocks(blocks) -> str:
    out = []
    for b in blocks:
        kind, *args = b
        if kind == "raw":
            out.append(args[0])
        elif kind == "p":
            out.append(P(*args))
        else:
            out.append(BLOCKS[kind](*args))
    return "\n".join(out)


# ---------- case study page ----------
def case_page(c: dict, nxt: dict, prev: dict) -> str:
    grey, black = c["h1"]
    links = "".join(
        f'<a class="btn lg{" ghost" if i else ""}" href="{href}" target="_blank" rel="noopener">{label} {I["ne"]}</a>' for i, (label, href) in enumerate(c.get("links", []))
    )
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["meta"])
    facts = "".join(f'<div class="fact rv"><b class="num">{n}</b><span>{label}</span></div>' for n, label in c["facts"])
    chapters = []
    for ch in c["chapters"]:
        chapters.append(
            f'<section class="chapter"><div class="chapter-h"><p class="eyebrow">{ch["eyebrow"]}</p><h2>{ch["title"]}</h2></div>'
            f'<div class="chapter-b">{render_blocks(ch["blocks"])}</div></section>'
        )
    hero = c.get("hero")
    hero_html = f'<div class="mount" style="--i:2;transform-origin:50% 0">{browser(hero[0], hero[1], hero[2], dark=len(hero) > 3 and hero[3], eager=True)}</div>' if hero else ""
    body = f"""<main id="main">
<div class="wrap">
  <header class="case-hero">
    <a class="back" href="index.html#work">{I['left']} All work</a>
    {chips(c['chips'])}
    <h1 class="h1 mount"><span class="g">{grey}</span><br>{black}</h1>
    <p class="lead mount" style="--i:1">{c['lede']}</p>
    {f'<div class="row mount" style="--i:1">{links}</div>' if links else ''}
  </header>
  {hero_html}
  <dl class="meta" style="margin-top:clamp(28px,4vw,56px)">{meta}</dl>
  <div class="facts" data-stagger style="margin-top:var(--gap)">{facts}</div>
  {''.join(chapters)}
  <section class="sec">
    <div class="next" data-stagger>
      <a class="rv" href="{prev['file']}"><span class="eyebrow">Previous</span><span class="h3">{prev['name']}</span></a>
      <a class="go rv" href="{nxt['file']}"><span class="eyebrow">Next case study</span><span class="h3">{nxt['name']}</span></a>
    </div>
  </section>
</div>
</main>
"""
    name, path = plain(c["name"]), f"work-{c['slug']}.html"
    ld = article_ld(f"{name} case study", plain(f"{grey} {black}"), c["desc"], path, "og-image.png", name)
    return head(f"{name} case study | Jericho Tinimbang", c["desc"], path, ld=ld, kind="article") + nav(False) + body + footer()



# ---------- teardown pages (Wise, Figma): article text lives in build/teardowns/ ----------
def teardown_page(t: dict, nxt: dict, prev: dict) -> str:
    import json

    src = ROOT / "build" / "teardowns"
    m = json.loads((src / f"{t['slug']}.json").read_text(encoding="utf-8"))
    article = (src / f"{t['slug']}.html").read_text(encoding="utf-8").replace("{{info}}", I["info"])
    facts = "".join(f'<div class="fact rv"><b class="num">{e(n)}</b><span>{e(label)}</span></div>' for n, label in m["stats"])
    pct, left, right = t["meter"]
    body = f"""<main id="main">
<div class="wrap">
  <header class="case-hero">
    <a class="back" href="index.html#cases">{I['left']} All work</a>
    {chips([("blue", "Self-initiated teardown"), t["sector"], e(m["read"])])}
    <h1 class="h1 long mount">{e(m['h1'])}</h1>
    <p class="lead mount" style="--i:1">{m['lead']}</p>
    <p class="byline mount" style="--i:1"><img src="assets/img/avatar.webp" alt="" width="56" height="56">By Jericho Tinimbang &#183; Full-stack Marketer</p>
    {note(e(m['disclaimer']))}
  </header>
  <div class="facts" data-stagger>{facts}</div>
  <div class="tcard rv" style="margin-top:var(--gap)">
    <span class="meter big" style="--w:{pct}%"><i></i></span>
    <span class="meter-lab"><span>{left}</span><span>{right}</span></span>
    <p class="tiny muted">{e(t['cap'])}</p>
  </div>
  {article}
  <section class="sec">
    <div class="panel pad-l center bel-zone">
      {bels(bel("Funnel", 5, 12, 108, .22, 12, -8), bel("Search", 85, 10, 96, .28, -10, 8), bel("Paper plane", 82, 66, 72, .12, 10, -4, small=0))}
      <h2 class="h3">{e(m['ending']['title'])}</h2>
      <p class="lead" style="max-width:60ch">{m['ending']['text']}</p>
      <div class="row" style="justify-content:center"><a class="btn lg dark" href="{C.LINKEDIN}" target="_blank" rel="noopener">Message me on LinkedIn {I['ne']}</a><a class="btn lg ghost" href="index.html#contact" style="background:var(--card)">Get in touch</a></div>
    </div>
  </section>
  {note(m['sources'])}
  <section class="sec">
    <div class="next" data-stagger>
      <a class="rv" href="{prev['file']}"><span class="eyebrow">Previous</span><span class="h3">{prev['name']}</span></a>
      <a class="go rv" href="{nxt['file']}"><span class="eyebrow">Next case study</span><span class="h3">{nxt['name']}</span></a>
    </div>
  </section>
</div>
</main>
"""
    ld = article_ld(f"{t['name']} lifecycle teardown", plain(m["h1"]), m["desc"], t["file"], t["og"], t["name"])
    return head(f"{t['name']} lifecycle teardown | Jericho Tinimbang", m["desc"], t["file"], t["og"], ld=ld, kind="article") + nav(False) + body + footer()



# ---------- blog: article text lives in build/blog/ ----------
BLOG_COLOURS = {"red": "#ff0033", "blue": "#0449ff", "green": "#1fbf5f", "violet": "#8a56ff"}


def blog_meta(b: dict) -> dict:
    m = json.loads((ROOT / "build" / "blog" / f"{b['slug']}.json").read_text(encoding="utf-8"))
    return dict(m, slug=b["slug"], date=b["date"], file=f"blog-{b['slug']}.html", og=f"og-blog-{b['slug']}.png")


def nice_date(d: str) -> str:
    import datetime

    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")


def blog_page(m: dict, nxt: dict) -> str:
    article = (ROOT / "build" / "blog" / f"{m['slug']}.html").read_text(encoding="utf-8").replace("{{info}}", I["info"])
    facts = "".join(f'<div class="fact rv"><b class="num">{e(n)}</b><span>{e(label)}</span></div>' for n, label in m.get("stats", []))
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in m["sources"])
    dot = f'<span style="width:8px;height:8px;border-radius:50%;background:{BLOG_COLOURS[m["colour"]]}"></span>'
    body = f"""<main id="main">
<div class="wrap">
  <header class="case-hero">
    <a class="back" href="blog.html">{I['left']} All posts</a>
    {chips([("", dot + e(m["category"])), e(nice_date(m["date"])), e(m["read"])])}
    <h1 class="h1 long mount">{e(m['h1'])}</h1>
    <p class="lead mount" style="--i:1">{m['lead']}</p>
    <p class="byline mount" style="--i:1"><img src="assets/img/avatar.webp" alt="" width="56" height="56">By Jericho Tinimbang &#183; Full-stack Marketer</p>
  </header>
  <figure class="blog-hero mount" style="--i:2"><img src="assets/img/blog/{m['slug']}.jpg" alt="{e(m['category'])}: {e(m['stats'][0][0])} {e(m['stats'][0][1])}" width="1600" height="900" fetchpriority="high"></figure>
  {f'<div class="facts" data-stagger>{facts}</div>' if facts else ''}
  {article}
  {note(e(m['note']))}
  <section class="sec">
    <div class="chapter"><div class="chapter-h"><p class="eyebrow">Sources</p></div><div class="chapter-b"><ul class="rv">{srcs}</ul></div></div>
  </section>
  <section class="sec">
    <div class="panel pad-l center bel-zone">
      {bels(bel("Megaphone", 6, 14, 100, .22, 12, -8), bel("Spark trio", 86, 12, 80, .28, -10, 8), bel("Paper plane", 82, 66, 72, .12, 10, -4, small=0))}
      <h2 class="h3">One post a week, for people who run marketing.</h2>
      <p class="lead" style="max-width:56ch">I write about brand, web, ads and data, with the sources. Follow along on LinkedIn, or get in touch if your team needs someone who does all four.</p>
      <div class="row" style="justify-content:center"><a class="btn lg dark" href="{C.LINKEDIN}" target="_blank" rel="noopener">Follow on LinkedIn {I['ne']}</a><a class="btn lg ghost" href="index.html#contact" style="background:var(--card)">Get in touch</a></div>
    </div>
  </section>
  <section class="sec">
    <div class="next" data-stagger>
      <a class="rv" href="blog.html"><span class="eyebrow">Blog</span><span class="h3">All posts</span></a>
      <a class="go rv" href="{nxt['file']}"><span class="eyebrow">Next post</span><span class="h3">{e(nxt['title'])}</span></a>
    </div>
  </section>
</div>
</main>
"""
    ld = article_ld(m["title"], m["h1"], m["desc"], m["file"], m["og"], m["category"]).replace('"inLanguage"', f'"datePublished":"{m["date"]}","inLanguage"', 1)
    return head(f"{m['title']} | Jericho Tinimbang", m["desc"], m["file"], m["og"], ld=ld, kind="article") + nav(False) + body + footer()


def blog_index(posts: list[dict]) -> str:
    cards = "".join(
        f'<a class="tcard rv blog-card" href="{p["file"]}"><img class="blog-thumb" src="assets/img/blog/{p["slug"]}.jpg" alt="" width="1600" height="900" loading="lazy" decoding="async"><div class="chips"><span class="chip"><span style="width:8px;height:8px;border-radius:50%;background:{BLOG_COLOURS[p["colour"]]}"></span>{e(p["category"])}</span><span class="chip line">{e(nice_date(p["date"]))}</span><span class="chip line">{e(p["read"])}</span></div>'
        f'<h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><span class="tiny">Read the post {I["right"]}</span></a>'
        for p in posts
    )
    body = f"""<main id="main">
<div class="wrap">
  <header class="case-hero">
    <a class="back" href="index.html">{I['left']} Home</a>
    {chips([("blue", "Blog"), "For CEOs and heads of marketing"])}
    <h1 class="h1 mount"><span class="g">Notes on brand, web, ads and data.</span><br>What works, with the sources.</h1>
    <p class="lead mount" style="--i:1">Case studies of campaigns that worked, what changed in the tools, and methods you can use on Monday. Every number links to where it came from.</p>
  </header>
  <div class="grid-2 blog-grid" data-stagger>{cards}</div>
</div>
</main>
"""
    return head("Blog | Jericho Tinimbang", "Weekly notes for CEOs and heads of marketing on brand, web, ads and data: case studies, tool changes and methods, with sources.", "blog.html") + nav(False) + body + footer()


# ---------- home ----------
def home() -> str:
    ext = ' target="_blank" rel="noopener"'

    def im(src: str, alt: str = "", w: int = 480, h: int = 480, eager: bool = False) -> str:
        load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
        return f'<img src="assets/img/{src}" alt="{e(alt)}" width="{w}" height="{h}" {load}>'

    def pic(m: str) -> str:
        if m in NOTE_ELS:
            name, tint = NOTE_ELS[m]
            return f'<span class="pic el" style="--t:{tint}">{element(name)}</span>'
        return f'<span class="pic">{PICS[m]}</span>'

    def fly(spec: str, small: str = "") -> str:
        return f' data-fly="{spec}"' + (f' data-fly-s="{small}"' if small else "")

    def pill(cls: str, icon: str, label: str, action: str, href: str, spec: str = "", btn: str = "blue", small: str = "", area: str = "", tilt: float = 0) -> str:
        attr = fly(spec, small) if spec else ' data-rel="0,200,0,1"'
        return (
            f'<a class="blk {area} blk-pill" href="{href}"{ext}{attr}>'
            f'<span class="ico {cls}">{I[icon]}</span><span class="grow">{label}</span><span class="btn sm {btn}">{action}</span></a>'
        )

    deck = "".join(
        f'<span class="deck-card" style="--k:{k}" data-k="{k}" data-cap="{e(cap)}">{im(f"work/{name}.webp", cap, 800, 800, eager=k == 0)}</span>'
        for k, (name, cap) in enumerate(C.DECK)
    )
    tools = "".join(f'<span class="ict" style="--c:{c};--f:{f}" title="{e(LOGOS[n]["title"])}">{logo(n)}</span>' for n, c, f in C.TOOLS)
    sticker = (
        '<svg viewBox="0 0 120 120" aria-hidden="true"><defs><path id="st-c" d="M60 60m-44 0a44 44 0 1 1 88 0a44 44 0 1 1-88 0"/></defs>'
        '<circle cx="60" cy="60" r="60" fill="var(--invert)"/><text fill="var(--invert-ink)" font-size="11.5" font-weight="600" letter-spacing="2.2"><textPath href="#st-c">'
        f'{C.STICKER}</textPath></text><path fill="#ff0033" d="M60 42l4.200 13.800L78 60l-13.800 4.200L60 78l-4.200-13.800L42 60l13.800-4.200z"/></svg>'
    )

    grid = "".join([
        f'<div class="blk g-head blk-head" data-rel="0,-90,0,1.2,0">{C.GRID_HEAD}</div>',
        f'<button type="button" class="blk g-deck deck" aria-label="Brand work. Click to see the next piece."{fly("86,90,8", "100,122,8")}>{deck}<span class="deck-cap"></span></button>',
        f'<span class="blk g-sticker" aria-hidden="true"{fly("60,74,24", "84,60,24")}>{sticker}</span>',
        f'<a class="blk g-cerca blk-tile navy" href="work-cerca-talent.html" aria-label="Cerca Talent case study"{fly("64,9,8", "92,82,8")}><img src="assets/img/work/cerca-icon.svg" alt="" width="100" height="100"></a>',
        f'<button type="button" class="blk g-phone blk-tall" data-lb="assets/img/work/mh-site-ph.webp" data-cap="McMurry &amp; Hughes on a phone"{fly("34,5,-6", "8,-2,-6")}>{phone_frame("mh-site-ph.webp", "McMurry & Hughes site on a phone", "#fcfcfa", eager=True)}</button>',
        f'<a class="blk g-ww blk-tile round" href="work-windward.html" aria-label="Windward Recruiting case study"{fly("88,47,38", "52,96,38")}>{MARKS["windward"]}</a>',
        pill("in", "in", "Jericho Tinimbang", "Connect", C.LINKEDIN, "82,20,24", small="122,10,24", area="g-li", tilt=-1.5),
        pill("ig", "ig", "@jerichocarlo.at", "Follow", C.INSTAGRAM, "15,61,-22", small="-22,68,-22", area="g-ig", tilt=1.5),
        f'<a class="blk g-tools blk-tools" href="#stack" aria-label="Tools I use"{fly("30,93,-8", "28,112,-8")}><span class="tools-lab">Tools I work in</span><span class="tools-grid">{tools}</span></a>',
        f'<a class="blk g-site blk-site" href="work-amber-studios.html" data-rel="0,200,0,1" aria-label="Amber Studios case study"><span class="site-bar"><span class="lights" aria-hidden="true"><i></i><i></i><i></i></span><span class="site-url">amber studios</span><span class="chip blue">Pitch concept</span></span><span class="site-shot">{im("work/amber-site-d0.webp", "Amber Studios home page concept", 1600, 1000)}</span></a>',
        f'<a class="blk g-mh blk-tile sharp" href="work-mcmurry-hughes.html" aria-label="McMurry &amp; Hughes case study"{fly("16,24,-24", "10,84,-24")}>{MARKS["mh"]}</a>',
        f'<a class="blk g-amber blk-tile light soft" href="work-amber-studios.html" aria-label="Amber Studios case study"{fly("4,90,19", "-8,108,19")}>{MARKS["amber"]}</a>',
        pill("gh", "gh", "github.com/jerichocarloat", "View", C.GITHUB, btn="dark", area="g-gh", tilt=1),
        f'<a class="blk g-cv blk-pill" href="{C.RESUME}" data-rel="0,200,0,1"><span class="ico ml">{I["down"]}</span><span class="grow">R&eacute;sum&eacute;, one page</span><span class="btn sm dark">PDF</span></a>',
    ])
    notes = "".join([
        f'<div class="blk blk-note text w2" data-rel="0,200,0,1"><p class="eyebrow" style="font-size:12px">Who I am</p>{"".join(f"<p>{p}</p>" for p in C.ABOUT)}</div>',
    ] + [
        f'<div class="blk blk-note" data-rel="0,200,0,1">{pic(m)}<div class="stack" style="--s:6px"><h3>{t}</h3><p>{d}</p></div></div>' for m, t, d in C.NOTES
    ])

    previews = []
    for n, w in enumerate(C.WORK):
        facts = "".join(f'<div><b class="num">{a}</b><span>{b}</span></div>' for a, b in w["facts"])
        href = f'work-{w["slug"]}.html'
        wd, ht = dims(w["img"])
        # the same live-site and code links as the case study page, so a visitor can open the real thing from the home page
        case = next(c for c in C.CASES if c["slug"] == w["slug"])
        plinks = "".join(f'<a class="link" href="{u}" target="_blank" rel="noopener">{label} {I["ne"]}</a>' for label, u in case.get("links", []))
        previews.append(
            f'<span class="pv-mark"></span><article class="pv{" is-dark" if w.get("dark") else ""}" style="--z:{n + 1}">'
            f'<header class="pv-bar"><span class="lights" aria-hidden="true"><i></i><i></i><i></i></span><h3 class="pv-title">{w["name"]} {chips(w["chips"])}</h3><a class="btn sm outline" href="{href}">Case study</a></header>'
            f'<a class="pv-shot" href="{href}" aria-label="{e(w["alt"])}, open the case study"><img src="assets/img/work/{w["img"]}" alt="{e(w["alt"])}" width="{wd}" height="{ht}" loading="lazy" decoding="async"></a>'
            f'<footer class="pv-foot"><p>{w["blurb"]}</p><div class="facts-inline">{facts}</div><div class="pv-links">{plinks}</div></footer></article>'
        )

    pcards = []
    for i, (name, g, c, f, vis, items) in enumerate(C.PILLARS):
        body = "".join(f'<div class="pcard-item"><h3>{t}</h3><p>{d}</p>{chips(ch)}</div>' for t, d, ch in items)
        if vis[0] == "img":
            top = f'<div class="pcard-img">{im(vis[1], vis[2], 800, 500)}</div>'
        else:
            bars_ = "".join(
                f'<div class="mbar"><div class="lab"><span>{lab}</span><span class="num"><s>{a}</s> {b}</span></div><div class="trk"><i style="--w:{wa}%"></i><i class="now" style="--w:{wb}%"></i></div></div>'
                for lab, a, b, wa, wb in vis[1]
            )
            top = f'<div class="pcard-img chart" role="img" aria-label="{e(vis[2])}"><span class="chart-tag">Same budget, before and after</span>{bars_}</div>'
        pcards.append(
            f'<article class="pcard" data-rise="{200 - i * 40}" data-spring>{top}'
            f'<div class="pcard-body"><div class="row" style="--s:12px"><span class="pshape">{PSHAPE[g]}</span><h3 class="pcard-name">{name}</h3></div>{body}</div></article>'
        )

    dcards = "".join(
        f'<div class="dcard" style="--x:{x};--y:{y}" data-rise="{rise}" data-spring><div class="dcard-in" style="--rot:{rot}deg"><b class="num">{big}</b><span>{txt}</span><small style="color:{C.SOURCE_COLOURS.get(src, "inherit")}">{src}</small></div></div>'
        for big, txt, src, x, y, rot, rise in C.DCARDS
    )

    rows = []
    for i, row in enumerate(C.ROWS):
        tiles = "".join(
            f'<button type="button" class="tile" style="aspect-ratio:{ar}" data-lb="assets/img/{full}" data-cap="{e(cap)}"><img src="assets/img/{src}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button>'
            for src, full, cap, w, h, ar in row
        )
        rows.append(f'<div class="srow {"r" if i % 2 else "l"}">{tiles}</div>')

    igt = "".join(
        f'<a class="igt" href="{C.INSTAGRAM}"{ext} aria-label="{e(cap)}, on Instagram">{im(f"ig/{name}.webp", cap, w, h)}</a>'
        for name, cap, w, h in C.IG
    )

    def badge(ic: tuple) -> str:
        kind, val, c, fg = ic
        if kind == "wordmark":
            return f'<span class="wm" style="--c:{c}"><img src="assets/img/logos/{val}.svg" alt="{fg}" loading="lazy" decoding="async"></span>'
        inner = logo(val) if kind == "logo" else val
        return f'<span class="ict sm{" mono" if kind == "mono" else ""}" style="--c:{c};--f:{fg}">{inner}</span>'

    def feat(f: dict) -> str:
        v = f["vis"]
        if v[0] == "img":
            chips_ = "".join(f"<span>{s}</span>" for s in v[3])
            vis = f'<span class="feat-vis"><span class="feat-img">{im(v[1], v[2], 480, 480)}</span><span class="steps">{chips_}</span></span>'
        elif v[0] == "bars":
            vis = '<span class="feat-vis">' + "".join(
                f'<span class="mbar"><span class="lab"><span>{lab}</span><span class="num"><s>{a}</s> {b}</span></span><span class="trk"><i style="--w:{wa}%"></i><i class="now" style="--w:{wb}%"></i></span></span>' for lab, a, b, wa, wb in v[1]
            ) + "</span>"
        else:
            vis = f'<span class="feat-vis"><span class="meter" style="--w:{v[1]}%"><i></i></span><span class="meter-lab"><span>{v[2]}</span><span>{v[3]}</span></span></span>'
        return (
            f'<a class="feat {f["cls"]} rv" href="{f["href"]}"><span class="kind"><span class="row" style="--s:10px">{badge(f["icon"])}<span>{f["kind"]}</span></span><span class="go">{I["ne"]}</span></span>'
            f'{vis}<span class="feat-main"><b class="num">{f["big"]}</b><span><h3>{f["name"]}</h3><p>{f["txt"]}</p></span></span></a>'
        )

    feats = "".join(feat(f) for f in C.FEATURES)

    xp = "".join(
        f'<div class="xp-item"><div class="row between" style="--s:6px"><h4>{org}</h4><span class="when num">{when}</span></div><p style="color:var(--fg)">{role}</p><p>{txt}</p></div>'
        for org, role, when, txt in C.XP
    )
    certs = "".join(f'<a class="chip line" href="{href}" target="_blank" rel="noopener">{label} {I["ne"]}</a>' for label, href in C.CERTS)
    edu = "".join(f'<div class="xp-item"><div class="row between" style="--s:6px"><h4>{a}</h4><span class="when num">{c}</span></div><p>{b}</p></div>' for a, b, c in C.EDU)

    body = f"""<main id="main">
<section class="hero" id="top">
  <div class="hero-text">
    <p class="wordmark">{SIG}<span class="wordmark-t">Jericho Tinimbang</span></p>
    <h1 class="h1"><span class="g lit"><span style="--c:#ff0033;--n:0" data-t="Brand,">Brand,</span> <span style="--c:#0449ff;--n:1" data-t="web,">web,</span> <span style="--c:#1fbf5f;--n:2" data-t="ads">ads</span> &amp; <span style="--c:#8a56ff;--n:3" data-t="data.">data.</span></span><br>One marketer.</h1>
  </div>
  <div class="hero-cta">
    <a class="btn lg" href="#work">See the work</a>
    <a class="link" href="{C.RESUME}">Download r&eacute;sum&eacute;</a>
  </div>
</section>

<section class="profile wrap" id="about">
  <div class="profile-id">
    <div class="avatar">{im('avatar.webp', 'Jericho Tinimbang', 600, 600, eager=True)}</div>
    <h2 class="name">Jericho<br>Tinimbang</h2>
    <p class="bio">A full-stack marketer who came in through art.</p>
    {chips([('', '<i class="dot"></i>Open to marketing roles'), ('line', 'Budapest or remote')])}
  </div>
  <div class="pgrid-wrap"><div class="pgrid">{grid}</div><div class="pnotes">{notes}</div></div>
</section>

<section class="wrap" id="work">
  <div class="center bel-zone" style="padding-block:clamp(56px,9vw,120px) 0">
    {bels(bel("Pen nib", 5, 12, 118, .22, 14, -10), bel("Browser", 84.5, 6, 128, .3, -10, 8), bel("Megaphone", 4, 88, 80, .08, 12, -6, small=0), bel("Line chart", 89, 87, 76, .08, -8, 4, small=0))}
    <h2 class="h2"><span class="g">Six brands.</span><br>Strategy to working site.</h2>
    <p class="lead">One paid engagement, one paid trial and four pitch concepts. Each one starts with the positioning and ends with a site you can click through.</p>
  </div>
  <div class="previews">{''.join(previews)}</div>
</section>

<section class="wrap" id="stack" style="padding-block:var(--gap)">
  <div class="panel stairs-panel" data-rise="360">
    <div class="stairs-top"><h2 class="h3">One person,</h2><p class="lead" style="max-width:34ch">Most teams hire three people for this. I plan it, build it and measure it myself.</p></div>
    <div class="stairs">{''.join(pcards)}</div>
    <div class="stairs-foot">{bels(bel("Layers", w=92, drift=.1, spin=8, rot=-6, small=52), bel("Window stack", w=84, drift=.16, spin=-8, rot=5, small=48), bel("Stack bars", w=76, drift=.22, spin=10, rot=-3, small=44), flow=True)}<p class="h3 stairs-end">the full stack</p></div>
  </div>
</section>

<section class="wrap" id="results" style="padding-bottom:var(--gap)">
  <div class="duo">
    <div class="panel drag-area">{dcards}<span class="drag-hint">Drag the cards around.</span></div>
    <div class="panel duo-copy">
      <p class="eyebrow">Measured results</p>
      <h2 class="h2">And the numbers moved</h2>
      {bels(bel("Bar chart", w=84, drift=.1, spin=6, rot=-4, small=52), bel("Growth arrow", w=92, drift=.18, spin=-8, rot=4, small=56), bel("Target", w=76, drift=.26, spin=12, rot=-6, small=48), flow=True)}
    </div>
  </div>
</section>

<section id="craft">
  <div class="wrap"><div class="panel pad-l center bel-zone">
    {bels(bel("Palette", 6, 16, 124, .2, 14, -10), bel("Pencil", 16, 60, 78, .3, -12, 6, small=0), bel("Picture", 83, 14, 112, .26, -10, 8), bel("Swatches", 76, 58, 86, .14, 12, -6))}
    <h2 class="h3">{C.MADE_TITLE}</h2>
    <p class="lead">{C.MADE}</p>
  </div></div>
  <div class="wrap"><div class="rows">{''.join(rows)}</div></div>
  <div class="wrap"><div class="panel pad-l center bel-zone" data-rise="200" id="film">
    {bels(bel("Camera", 4.5, 5, 112, .2, 12, -10), bel("Aperture", 87, 6, 92, .28, -40, 0), bel("Sun", 79, 25, 60, .12, 30, 0, small=0))}
    <h2 class="h3">And behind the camera too</h2>
    <p class="lead">{C.CAMERA}</p>
    <div class="igrid">{igt}</div>
    <a class="igbar" href="{C.INSTAGRAM}"{ext}><span class="ico ig">{I['ig']}</span><span class="grow"><b>@jerichocarlo.at</b> <span>Photo and video on Instagram</span></span><span class="btn sm blue">Follow</span></a>
  </div></div>
</section>

<section class="wrap" id="cases" style="padding-block:clamp(24px,4vw,40px)">
  <div class="features" data-stagger>{feats}</div>
</section>

<section class="wrap" id="experience">
  <div class="resume">
    <div class="resume-copy">
      <h2 class="h2">Hire one.<br>Get the stack.</h2>
      <p class="lead">Fintech, agency, recruiting and freelance.<br>The short version is on the cards.<br>The full r&eacute;sum&eacute; is one page.</p>
      <div class="row"><a class="btn lg" href="{C.RESUME}">Download r&eacute;sum&eacute; {I['down']}</a></div>
      <button type="button" class="link" data-swap data-a="Show education and certificates" data-b="Show experience" aria-pressed="false">Show education and certificates</button>
    </div>
    <div class="cards2">
      <div class="rcard is-back"><span class="rcard-tag">SCHOOL</span><h3>Education</h3><p class="sub">And the certificates</p>{edu}<div class="xp-item"><h4>Certificates</h4><div class="chips" style="margin-top:6px">{certs}</div></div></div>
      <div class="rcard is-front"><span class="rcard-tag">WORK</span><h3>Experience</h3><p class="sub">2020 to 2026</p>{xp}</div>
    </div>
  </div>
</section>

<section class="wrap" id="contact" style="padding-bottom:var(--gap)">
  <div class="panel pad-l center">
    <h2 class="h3"><span class="g">{C.CTA_GREY}</span><br>{C.CTA_BLACK}</h2>
    <p class="lead">{C.CTA_LEAD}</p>
    <div class="mail"><span id="mail">{C.EMAIL}</span><button class="btn sm" type="button" data-copy="{C.EMAIL}" data-target="#mail">Copy</button></div>
    <div class="row" style="justify-content:center"><a class="btn lg dark" href="{C.LINKEDIN}"{ext}>Message me on LinkedIn {I['ne']}</a><a class="btn lg ghost" href="{C.RESUME}" style="background:var(--card)">Download r&eacute;sum&eacute; {I['down']}</a></div>
  </div>
</section>
</main>
"""
    ld = jsonld(
        {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Jericho Tinimbang", "description": C.HOME_DESC, "inLanguage": "en", "publisher": {"@id": PERSON_ID}},
        {"@type": "ProfilePage", "@id": f"{SITE}/#profile", "url": f"{SITE}/", "name": C.HOME_TITLE, "isPartOf": {"@id": f"{SITE}/#website"}, "mainEntity": {"@id": PERSON_ID}},
        person_node(full=True),
    )
    return head(C.HOME_TITLE, C.HOME_DESC, "index.html", intro=True, ld=ld, kind="profile") + INTRO + nav(True) + body + footer()


# ---------- 404, sitemap, robots ----------
def not_found() -> str:
    body = f"""<main id="main">
<section class="wrap" style="padding-block:clamp(110px,18vh,190px) clamp(40px,8vh,90px)">
  <div class="panel pad-l center">
    <p class="eyebrow">Error 404</p>
    <h1 class="h3"><span class="g">This page isn&rsquo;t here.</span><br>The work still is.</h1>
    <p class="lead">The link may be old or mistyped. Everything lives on the home page.</p>
    <div class="row" style="justify-content:center"><a class="btn lg dark" href="index.html">Go to the home page</a><a class="btn lg ghost" href="index.html#work" style="background:var(--card)">See the work</a></div>
  </div>
</section>
</main>
"""
    # served by the host for any missing address, so asset and link paths are anchored to the site root
    return head("Page not found | Jericho Tinimbang", "This page does not exist. Go to the home page to see the work.", "404.html", index=False, base='<base href="/">\n') + nav(False) + body + footer()


def sitemap(files: list[str]) -> str:
    import datetime

    day = datetime.date.today().isoformat()
    rows = "".join(
        f"  <url><loc>{SITE}/{'' if f == 'index.html' else f}</loc><lastmod>{day}</lastmod><priority>{'1.0' if f == 'index.html' else '0.8'}</priority></url>\n" for f in files
    )
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def llms() -> str:
    """Plain-text summary for AI tools (llmstxt.org layout). Every line restates something already on the pages."""
    roles = {"mcmurry-hughes": "paid client engagement, 2026", "cs-septic": "paid trial, 2026", "maya": "in-house role, 2024 to 2025", "33-bondi": "agency role, 2025 to 2026"}
    line = lambda c: f"- [{plain(c['name'])}]({SITE}/work-{c['slug']}.html): {c['desc']}"  # noqa: E731
    work = "\n".join(f"- [{plain(c['name'])}]({SITE}/work-{c['slug']}.html) ({roles[c['slug']]}): {c['desc']}" for c in C.CASES if c["slug"] in roles)
    pitches = "\n".join(line(c) for c in C.CASES if c["slug"] not in roles)
    tears = "\n".join(
        f"- [{t['name']} lifecycle teardown]({SITE}/{t['file']}): " + json.loads((ROOT / "build" / "teardowns" / f"{t['slug']}.json").read_text(encoding="utf-8"))["desc"] for t in C.TEARDOWNS
    )
    blog = "\n".join(f"- [{m['title']}]({SITE}/{m['file']}): {m['desc']}" for m in (blog_meta(b) for b in C.BLOG))
    loc, edu, lang = C.NOTES[0], C.NOTES[1], C.NOTES[2]
    facts = f"- Role: Full-stack Marketer.\n- Location: {plain(loc[1])}. {plain(loc[2])}\n- Education: {plain(edu[1])}. {plain(edu[2])}\n- Languages: {plain(lang[1])}."
    return f"""# Jericho Tinimbang

> Jericho Tinimbang is a full-stack marketer based in Budapest, Hungary, open to marketing roles in Budapest or remote. The work covers brand strategy, identity, websites, paid media, CRM and analytics.

In Jericho's own words: "{plain(C.ABOUT[0])}"

## Facts

{facts}
- Skills: {", ".join(SKILLS)}.

## Work for clients and employers

{work}

## Pitch concepts

Self-initiated concepts made to show the full process. They were not commissioned or paid for by the companies named.

{pitches}

## Lifecycle teardowns

Self-initiated, outside-in analyses based on published company figures.

{tears}

## Blog

{blog}

## Contact

- [Website]({SITE}/)
- [LinkedIn]({C.LINKEDIN})
- [GitHub]({C.GITHUB})
- [Instagram]({C.INSTAGRAM})
- [Résumé (PDF)]({SITE}/{C.RESUME})
"""


ROBOTS = f"""User-agent: *
Allow: /
Disallow: /build/
Disallow: /brand/src/

Sitemap: {SITE}/sitemap.xml
"""


def fragment(page: str) -> str:
    """Artifact preview: page content without the document wrapper."""
    body = page.split("<body>", 1)[1].rsplit("</body>", 1)[0].replace(JS_URL, "assets/js/site.js")
    return (
        '<title>Jericho Tinimbang Portfolio</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
        f'<link rel="stylesheet" href="{FONTS}">\n<link rel="stylesheet" href="assets/css/site.css">\n'
        f"<script>document.documentElement.classList.add('js');{INTRO_JS}</script>\n" + body
    )


def main() -> None:
    out = {"index.html": home()}
    pages = [dict(c, file=f"work-{c['slug']}.html", kind="case") for c in C.CASES] + [dict(t, kind="teardown") for t in C.TEARDOWNS]
    for i, pg in enumerate(pages):
        nxt, prev = pages[(i + 1) % len(pages)], pages[i - 1]
        out[pg["file"]] = case_page(pg, nxt, prev) if pg["kind"] == "case" else teardown_page(pg, nxt, prev)
    posts = [blog_meta(b) for b in C.BLOG]
    out["blog.html"] = blog_index(posts)
    for i, m in enumerate(posts):
        out[m["file"]] = blog_page(m, posts[(i + 1) % len(posts)])
    out["sitemap.xml"] = sitemap(list(out))
    out["robots.txt"] = ROBOTS
    out["llms.txt"] = llms()
    out["404.html"] = not_found()
    for name, text in out.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name} ({len(text) // 1024} KB)")
    if len(sys.argv) > 2 and sys.argv[1] == "--preview":
        prev = Path(sys.argv[2])
        prev.mkdir(parents=True, exist_ok=True)
        (prev / "portfolio.html").write_text(fragment(out["index.html"]), encoding="utf-8")
        print(f"wrote preview fragment to {prev / 'portfolio.html'}")


if __name__ == "__main__":
    main()
