"""Own glyphs for tech entries without an official logo.

Every glyph is drawn on the same 24x24 grid and in the same line style
(stroke, round caps, no fill except small dots), so the fallback icons match
each other. `{c}` is replaced with the theme foreground colour.

This module is only used by build_icons.py.
"""

GLYPHS = {
    # template engines and languages without a brand logo
    "template": '<path d="M9 6 4 12l5 6M15 6l5 6-5 6"/>',
    # audio, radio and music tooling
    "wave": '<path d="M3 12h2l2-6 3 12 3-9 2 3h6"/>',
    # vector and design tools
    "vector": '<path d="M6 18 18 6M14 6h4v4"/><circle cx="6" cy="18" r="2"/>',
    # video and motion
    "film": '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 5v14M16 5v14M4 9h4M4 15h4M16 9h4M16 15h4"/>',
    # fuzzing and testing tools
    "bug": '<rect x="8" y="9" width="8" height="11" rx="4"/><path d="M12 9V6M9 6 7 4M15 6l2-2M8 12H4M16 12h4M8 17l-3 2M16 17l3 2"/>',
    # graph and node tooling
    "nodes": '<circle cx="6" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="12" cy="18" r="2"/><path d="M8 6h8M7 8l4 8M17 8l-4 8"/>',
    # security
    "shield": '<path d="M12 3 5 6v6c0 4 3 7 7 9 4-2 7-5 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    # quality scores
    "gauge": '<path d="M5 17a8 8 0 1 1 14 0"/><path d="m12 14 4-4"/><circle cx="12" cy="14" r="1.5"/>',
    # documents and provenance
    "document": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 11h6M10 15h6"/>',
    # databases
    "database": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6"/><path d="M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
    # services and panels
    "server": '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01M17 7h.01M17 17h.01"/>',
    # queues and jobs
    "queue": '<rect x="4" y="4" width="16" height="4" rx="1"/><rect x="4" y="10" width="16" height="4" rx="1"/><rect x="4" y="16" width="16" height="4" rx="1"/>',
    # payments
    "payment": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h3"/>',
    # app suites
    "grid": '<rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><rect x="14" y="14" width="6" height="6" rx="1"/>',
    # uploads and downloads
    "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3h16v-3"/>',
    "download": '<path d="M12 4v12M7 11l5 5 5-5"/><path d="M4 16v3h16v-3"/>',
    # mail servers
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    # secrets
    "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v3M20 12v2"/>',
    # CI workflows
    "workflow": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="8" r="2"/><path d="M6 7v10M8 5h5a5 5 0 0 1 5 5v0"/>',
    # containers and images
    "box-check": '<path d="M4 8 12 3l8 5v8l-8 5-8-5z"/><path d="m8 12 3 3 5-6"/>',
    # JSON processing
    "filter": '<path d="M4 5h16l-6 8v6l-4 2v-8z"/>',
    # games and game servers
    "gamepad": '<rect x="3" y="8" width="18" height="9" rx="4.5"/><path d="M8 11v4M6 13h4"/><circle cx="16" cy="12" r=".9" fill="{c}"/><circle cx="18" cy="14" r=".9" fill="{c}"/>',
    # Minecraft-style blocks
    "blocks": '<path d="M4 8 12 4l8 4-8 4z"/><path d="M4 8v8l8 4 8-4V8"/><path d="M12 12v8"/>',
    # neural networks
    "brain": '<circle cx="12" cy="12" r="3"/><circle cx="12" cy="5" r="1.2"/><circle cx="12" cy="19" r="1.2"/><circle cx="5" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/><path d="M12 9V6.2M12 15v2.8M9 12H6.2M15 12h2.8M9.9 9.9 7 7M14.1 9.9 17 7M9.9 14.1 7 17M14.1 14.1 17 17"/>',
    # AI generation and retrieval
    "spark": '<circle cx="12" cy="12" r="3"/><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>',
    # two-factor authentication
    "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
    # status pages
    "pulse": '<path d="M3 12h4l2-6 3 12 3-8 2 2h4"/>',
    # charts
    "chart": '<path d="M4 20V4M4 20h16"/><rect x="7" y="12" width="3" height="5"/><rect x="12" y="8" width="3" height="9"/><rect x="17" y="5" width="3" height="12"/>',
    # images
    "image": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.5"/><path d="m5 17 5-5 3 3 2-2 4 4"/>',
    # network scanning
    "radar": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 12 17 7"/><circle cx="12" cy="12" r="1" fill="{c}"/>',
    # layered state
    "layers": '<path d="m12 4 8 4-8 4-8-4z"/><path d="m4 12 8 4 8-4M4 16l8 4 8-4"/>',
    # test and lint checks
    "check-doc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="m9 13 2 2 4-5M9 8h6"/>',
    # code review and static analysis
    "code-search": '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5M8 10.5 9.5 12l3.5-4"/>',
    # version control
    "git": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="8" r="2"/><path d="M6 7v10M8 5h5a5 5 0 0 1 5 5v0"/>',
}
