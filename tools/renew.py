#!/usr/bin/env python3
"""Write the faculty-skim site. Facts come from build_site."""

import shutil

from build_site import (
    EMAIL,
    GITHUB,
    GROUPS,
    KAGGLE,
    LINKEDIN,
    MATCH,
    PATENT_TITLE,
    PROJECTS,
    PUBLISH_KO,
    ROOT,
    SITE,
    WHALE,
    FACTS,
    fill,
    esc,
    harden_html,
    project_href,
)

import ko_copy as KO

LANGS = ("en", "ko")

UI = {
    "en": {
        "skip": "Skip to content",
        "work": "Work",
        "record": "Patent and awards",
        "experience": "Experience",
        "education": "Education",
        "details": "details",
        "problem": "Problem",
        "role": "Role",
        "role_line": "Role",
        "method": "Method",
        "result": "Result",
        "prev": "Previous",
        "next": "Next",
        "all": "All work",
        "pager": "Adjacent projects",
        "code": "Code",
        "missing": "Page not found",
        "missing_body": "This address is not on the site.",
        "home_desc": "AI and robotics engineer deploying computer vision and robotics AI models onto production industrial and field robots. Across 6D pose estimation, real-time vision, autonomous perception, data pipelines, and imitation learning, I own the full cycle from model design and training to edge optimization and deployment. Key outcomes include perception across 300 production robots, a 96.6% auto-labeling cost reduction, a first-inventor 6D pose patent with 93% task success, and 84.0–93.8% live success at CES 2025.",
    },
    "ko": KO.UI,
}

# Short titles and the page sections. Numbers and claims are the CV figures.
# "result" and "role_line" are the one-line result and role shown under the
# title and in the home row. Each fact is stated once per page: "role" holds
# only role detail beyond role_line, and "outcome" only result detail beyond
# "result". An empty "role" or "outcome" leaves that section out.
PAGES = {
    "smart-farm-rail": {
        "title": "Smart Farm Monitoring Robot",
        "nav_title": "Smart Farm Monitoring Robot",
        "result": f"The amodal rail segmentation model reaches IoU {FACTS['rail_iou']}. The rail pose computed from the LiDAR point cloud goes to the team's entry controller in real time.",
        "role_line": "Designed the amodal rail segmentation model and the real-time LiDAR rail-pose estimator for docking. Entry and drive control were handled by teammates.",
        "desc": f"Rail perception for Daedong AILab's Smart Farm monitoring robot: amodal rail segmentation that keeps the rail shape under fallen leaves, and a real-time rail pose from the LiDAR point cloud for docking. The amodal rail segmentation model reaches IoU {FACTS['rail_iou']}.",
        "video": "rail",
        "problem": "Daedong AILab's Smart Farm monitoring robot photographs crops in a greenhouse. It drives the concrete corridor on mecanum wheels, then climbs onto a pair of floor pipes at the entrance of a crop row and rides them into the row. At the corridor end, the two pipes join in a U-shaped bend. To enter, the robot needs the rail's position and heading on the floor at the moment it rolls in. The map holds only a rough rail location, and real rails can sit shifted sideways.",
        "role": "",
        "method": [],
        "outcome": "",
    },
    "language-distilled-segmentation": {
        "title": "RT-100 Autonomous Transport & Weeding Robot",
        "nav_title": "RT-100 Autonomous Transport & Weeding Robot",
        "result": f"Deployed on all {FACTS['rt100_units']} production RT-100 robots, transport and weeding types. The caption-trained open-vocabulary model reaches LVIS Mask AP {FACTS['lvis_ap']}.",
        "role_line": "Developed the open-vocabulary perception models, fine-tuned them as closed-vocabulary models for RT-100 deployment, and implemented occupancy-grid mapping.",
        "desc": f"The open-vocabulary perception model in the RT-100 autonomous-driving vision stack, from its initial release to a caption-trained upgrade, its closed-vocabulary fine-tuning for deployment, and the occupancy grid built from its instance masks. Deployed on all {FACTS['rt100_units']} production RT-100 robots with TensorRT on embedded edge GPUs.",
        "video": "rt100",
        "thumb": {
            "src": "/assets/figures/open-vocab-upgrade.png",
            "w": 2640,
            "h": 1520,
            "alt": "Diagram of the upgraded model, a caption-trained open-vocabulary detector.",
        },
        "problem": "RT-100 is an autonomous transport and weeding robot for orchards. During development, perception needed open-vocabulary instance masks for objects outside a fixed label set; for production deployment, each model was converted to a closed-vocabulary detector and its masks mapped into a navigable occupancy grid.",
        "role": f"Built three generations of obstacle detectors in turn: an initial {FACTS['rgbd_ch']}-channel RGB-D CNN, a class-name open-vocabulary VLM, and a caption-trained transformer upgrade. Both open-vocabulary models were trained on labels from my auto-labeling pipeline.",
        "method": [
            (
                "Initial release: class-name text prompts",
                "With frozen vision and text encoders, I pre-trained lightweight vision and text adapters, a multi-scale feature neck, and jointly trained dual instance and semantic heads across multiple datasets. The instance head predicts boxes and instance masks via region-text alignment, while the semantic head classifies pixels against class-name text embeddings. I added text-prompt inference and closed-vocabulary conversion for orchard deployment.",
            ),
            (
                "Why the upgrade",
                "The initial release learned only from short class names with a frozen text encoder. The upgrade trains its own compact text encoder on richer object and image captions while keeping a mask head so downstream occupancy mapping receives instance masks.",
            ),
            (
                "Upgrade: caption-trained detector",
                "The upgrade is a query-based transformer detector pairing a frozen vision backbone with a multi-scale projector and a transformer decoder. At inference, the trained compact text encoder embeds any list of category names, and those embeddings select the decoder queries and score each class. The mask head reads high-resolution features together with the decoder queries and returns masks at the original image resolution.",
            ),
            (
                "Training the upgrade",
                "Training uses category names, object captions, and image captions. A frozen language teacher, with caption embeddings precomputed offline, aligns caption representations with matched queries and pooled image features alongside mask supervision. Because the caption branch runs only during training, it adds no inference cost.",
            ),
            (
                "Closed-vocabulary fine-tuning for deployment",
                "Before deployment, the text encoder was removed from both pretrained open-vocabulary models, and each was fine-tuned on orchard data as a closed-vocabulary model for domain adaptation. All three generations were converted with TensorRT and deployed on the transport and weeding robots in turn.",
            ),
            (
                "Mapping masks into the occupancy grid",
                "An RGB-D point cloud is reduced to voxels, and each voxel center is projected into the camera image. Instance-mask-selected voxels are mapped into a navigable 3D occupancy grid with temporal filtering and obstacle-margin inflation for path planning.",
            ),
        ],
        "outcome": "Deployed on embedded edge GPUs with TensorRT across production RT-100 robots, feeding instance-mask occupancy grids directly to navigation.",
    },
    "auto-labeling": {
        "title": "Auto-Labeling & Data Collection",
        "nav_title": "Auto-Labeling & Data Collection",
        "result": f"Reduced per-image labeling cost by {FACTS['cost_cut']} compared to outsourced crowdsourcing and cut video-path GPU memory from {FACTS['vram_before']} to {FACTS['vram_after']}.",
        "role_line": f"Led the project, distilled a lightweight {FACTS['distill_params']} model ({FACTS['distill_fps']}), and built the prompting, TensorRT FP16 inference, and post-processing pipeline. Serving and deployment were handled by the Backend team.",
        "desc": f"A prompt-guided auto-labeling pipeline and lightweight distilled model for images and video at Daedong AILab. Reduced per-image labeling cost by {FACTS['cost_cut']} compared to outsourced crowdsourcing.",
        "video": "auto",
        "problem": "Before this pipeline, orchard segmentation data and region-grounded vision-language data were labeled manually, making large-scale dataset iteration slow and expensive.",
        "role": "Beyond the inference pipeline and distilled model, I defined the label taxonomy, wrote annotation guidelines, recruited orchards for data collection, and built the three-stage captioning pipeline.",
        "method": [
            "Interactive click prompts refine single-frame object masks and propagate consistent track IDs across video frames, with cleanup exporting COCO polygons and RLE masks.",
            "Distilled a lightweight student model from a vision foundation teacher in two stages (image, then video), compressing reference-frame mask spatial information and propagating masks via memory attention.",
            "Optimized video-path throughput and memory via TensorRT FP16 engines, shared image/video encoders, and CPU-GPU transfer and memory offload optimizations.",
        ],
        "outcome": "Deployed internally at Daedong AILab; its outputs trained both generations of the RT-100 open-vocabulary perception models.",
    },
    "strawberry-cultivation": {
        "title": "CES 2025 Strawberry Cultivation Robot",
        "result": f"Diffusion Policy reached a success rate of {FACTS['transplant']} for transplanting, {FACTS['thinning']} for flower thinning, and {FACTS['runner']} for runner handling. The policies ran live at the {FACTS['ces']} booth.",
        "role_line": "Led the vision side, the data pipeline, and Diffusion Policy training for all three tasks.",
        "desc": f"Diffusion Policy for three strawberry cultivation tasks, trained on UMI demonstrations. The policies reached a success rate of {FACTS['transplant']} for transplanting, {FACTS['thinning']} for flower thinning, and {FACTS['runner']} for runner handling. The policies ran live at the {FACTS['ces']} booth.",
        "video": "strawberry",
        "problem": "A strawberry cultivation robot has to transplant seedlings, thin flowers, and handle runners. Each task gets its own policy, learned from human demonstrations recorded with a Universal Manipulation Interface (UMI) — a hand-held gripper with a wrist-mounted GoPro that matches the camera viewpoint on the robot arm.",
        "role": "Owned the pipeline from raw GoPro recordings to a trained policy per task on top of the open-source UMI and Diffusion Policy codebase, adding manual trajectory review, automated bad-trajectory filtering, and SLAM cleanup. Robot-side action post-processing was handled by teammates.",
        "method": [],
        "outcome": "",
    },
    "cad-free-assembly": {
        "title": "CAD-Free Assembly",
        "result": "93% task success across 1,000 in-house trials.",
        "role_line": "Built the pose pipeline that turns a 2D camera image into the target 6D tool pose.",
        "desc": "6D tool-pose estimation for robot assembly from a 2D camera, with no CAD model of the part. 93% task success across 1,000 in-house trials. Basis of Korean Patent 10-2694987.",
        "video": "cad",
        "problem": "The robot has to assemble a part that has no CAD model. At run time it has only a 2D camera, so it needs the target 6D tool pose from that image.",
        "role": "Owned the end-to-end 6D pose pipeline from image matching to the target tool frame. This work is the basis of Korean Patent 10-2694987, on which I am the first of 2 inventors.",
        "method": [
            "Segmentation finds the target region in the live 2D image, and that region is converted to grayscale. LightGlue matches keypoints in the region to keypoints in the image of the stored reference RGB-D capture.",
            "An epipolar filter with essential-matrix RANSAC removes matches that break the two-view geometry. Each remaining match takes its depth from the reference capture, and matches without valid depth are dropped.",
            "solvePnP with RANSAC turns the 3D-2D matches into the metric 6D pose of the part in the live camera frame. Chaining that pose with the eye-to-hand calibration and the stored reference tool pose gives the target 6D tool pose.",
        ],
        "outcome": "",
    },
    "bin-picking": {
        "title": "CAD-Based Bin Picking",
        "result": "89% task success across 1,000 in-house, fixed-environment trials, moving five object types into an empty container.",
        "role_line": "Trained the instance segmentation model and built the CAD-template alignment.",
        "desc": "RGB-D bin picking for objects with known CAD geometry. 89% task success across 1,000 in-house, fixed-environment trials on five object types.",
        "video": "bin",
        "problem": "A robot has to pick objects with known CAD geometry out of a bin, so it needs a pick pose for each object from an RGB-D image of the bin.",
        "role": "",
        "method": [
            "The instance segmentation model has separate unoccluded and hole classes. Hole masks are subtracted from object masks, and the remaining instance masks segment the point cloud.",
            "For each pick pose defined on the CAD model, a visible-surface template is built by hidden-point removal and expressed in that pick pose's tool frame. PCA initialization and point-to-point ICP align it to the segmented points.",
            "Poses with low registration fitness or high inlier RMSE are dropped. For each object, the best-scoring pick pose is kept, and the kept poses are ranked across objects and transformed into the robot base frame with the eye-to-hand calibration.",
        ],
        "outcome": "",
    },
    "ros-6d-vision": {
        "title": "Eye-to-Hand Calibration Automation",
        "result": "Deployed on site as a single executable and in use. Each ROS trigger updates the camera-to-robot calibration and reports its residual error.",
        "role_line": "Built the eye-to-hand calibration automation and its validation node.",
        "desc": "Deployed eye-to-hand calibration automation for a Zivid camera fixed outside the robot: ArUco board capture, a camera-to-robot solve with residual error, and a validation node.",
        "video": None,
        "problem": "A camera fixed outside the robot (eye-to-hand) measures poses in its own frame. The robot needs them in its base frame, so the camera-to-robot transform has to be calibrated and then checked.",
        "role": "",
        "method": [
            "Each ROS trigger captures a Zivid frame of an ArUco board, reads the robot tool pose, and estimates the marker poses with help from the point cloud.",
            "Every new pose pair updates the hand-eye calibration between the externally fixed camera and the end-effector-mounted ArUco board using a batch solver and the OpenCV Park method to estimate the camera-to-robot transform. The mean and standard deviation of the residual error are published after each capture.",
            "Captures and pose pairs are saved, so an interrupted session can resume. On a stop request, the final calibration matrix is written.",
            "The saved matrix is loaded by a separate validation node, which reports each marker's position and orientation in the robot base frame.",
        ],
        "outcome": "",
    },
    "license-plate": {
        "title": "License Plate Recognition",
        "result": "The real-time recognition pipeline is deployed in the field and in use.",
        "role_line": "Designed, trained, and optimized the real-time plate detection and OCR pipeline.",
        "desc": "Real-time car license plate recognition combining object detection and OCR for field deployment.",
        "video": None,
        "problem": "Field deployments require locating and reading vehicle license plates reliably in real time under varying camera angles and lighting.",
        "role": "",
        "method": [
            "Trained an object detection model to localize license plate regions in real-time video streams.",
            "Paired the detector with an OCR stage and optimized end-to-end inference for on-site deployment.",
        ],
        "outcome": "",
    },
}

CLIPS = {
    "rail": {
        "home": "/assets/video/home/smart-farm-rail.mp4",
        "full": "/assets/video/smart-farm-rail.mp4",
        "poster": "/assets/frames/smart-farm-rail-docking.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 1080,
        "full_h": 960,
        "orient": "square",
        "label": "Smart Farm monitoring robot aligning with the floor pipes and entering a greenhouse crop row (left) alongside synchronized 3D LiDAR point-cloud visualization (right).",
    },
    "rt100": {
        "home": "/assets/video/home/rt100.mp4",
        "full": "/assets/video/rt100.mp4",
        "poster": "/assets/frames/rt100-field.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 1280,
        "full_h": 720,
        "orient": "landscape",
        "label": "RT-100 weeding and transport robots driving in a field. Footage from the Daedong TV YouTube channel.",
    },
    "auto": {
        "home": "/assets/video/home/auto-labeling.mp4",
        "full": "/assets/video/auto-labeling.mp4",
        "poster": "/assets/frames/auto-labeling-canvas.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 1280,
        "full_h": 678,
        "orient": "landscape",
        "label": "Orchard video in the labeling tool, with masks carried to the next frames.",
    },
    "strawberry": {
        "home": "/assets/video/home/strawberry.mp4",
        "full": "/assets/video/strawberry-ces2025.mp4",
        "poster": "/assets/frames/strawberry-booth.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 540,
        "full_h": 960,
        "orient": "portrait",
        "label": "Strawberry cultivation at the CES 2025 booth.",
    },
    "cad": {
        "home": "/assets/video/home/assembly.mp4",
        "full": "/assets/video/cad-free-assembly.mp4",
        "poster": "/assets/frames/cad-room.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 1280,
        "full_h": 720,
        "orient": "landscape",
        "label": "Robot arm with a gripper assembling a part on a fixture, seen by a camera fixed on a stand.",
    },
    "bin": {
        "home": "/assets/video/home/bin-picking.mp4",
        "full": "/assets/video/bin-picking.mp4",
        "poster": "/assets/frames/bin-arm.jpg",
        "home_w": 720,
        "home_h": 404,
        "full_w": 1280,
        "full_h": 720,
        "orient": "landscape",
        "label": "A cobot arm during CAD-based bin picking.",
    },
}

WHEN = {
    "daedong": "May 2024–Present",
    "plaif": "Jan. 2023–Apr. 2024",
    "fs": "May 2022–Dec. 2022",
}

SCRIPT = """<script>
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("video").forEach(function (v) {
    v.muted = true;
    if (reduce) {
      v.removeAttribute("autoplay");
      v.pause();
      v.controls = true;
    }
  });
})();
</script>
"""


def group_of(project):
    return next(g for g in GROUPS if g["id"] == project["group"])


def employment(project, lang="en"):
    group = group_of(project)
    when = WHEN[project["group"]] if lang == "en" else KO.WHEN[project["group"]]
    return f"{group['org']}, {group['role']['en']}, {when}."


def lang_path(path, lang):
    """English path to the same page in lang. '/' and '/projects/x.html' style."""
    if lang == "en":
        return path
    return "/ko" + path


# Runs before paint on every page.
# - A stored choice (localStorage "lang", set by the KO/EN switch or by the
#   first visit) always wins, and nothing redirects.
# - First visit only (no stored value): if the visitor lands on the English
#   home page "/", the browser's first language starts with "ko", and the
#   referrer is empty or this site, go to /ko/ with location.replace.
#   Any other first visit, including a direct link to an English project
#   page or a link from another site, stays where it is.
# - The first visit stores the language it ends up on, so the rule runs once.
# No IP lookup.
LANG_SCRIPT = """<script>
(function () {
  var KEY = "lang";
  var page = document.documentElement.lang === "ko" ? "ko" : "en";
  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) { return; }
  if (stored === "en" || stored === "ko") return;
  var nav = ((navigator.languages && navigator.languages[0]) || navigator.language || "").toLowerCase();
  var ref = document.referrer;
  var local = !ref || ref.indexOf(location.origin + "/") === 0;
  var home = location.pathname === "/" || location.pathname === "/index.html";
  if (page === "en" && home && local && nav.slice(0, 2) === "ko") {
    try { localStorage.setItem(KEY, "ko"); } catch (e) {}
    location.replace("/ko/" + location.hash);
    return;
  }
  try { localStorage.setItem(KEY, page); } catch (e) {}
})();
</script>
"""

# Saves the choice when the KO/EN switch is clicked. The link still works without script.
SWITCH_SCRIPT = """<script>
document.querySelectorAll("a[data-lang]").forEach(function (a) {
  a.addEventListener("click", function () {
    try { localStorage.setItem("lang", a.getAttribute("data-lang")); } catch (e) {}
  });
});
</script>
"""

# Lightweight privacy-friendly visit counter (loaded async at body end; omits 404).
ANALYTICS_SCRIPT = (
    '<script data-goatcounter="https://imjaewoochoi.goatcounter.com/count" '
    'async src="https://gc.zgo.at/count.js"></script>\n'
)


def head(title, desc, path, lang="en"):
    own = lang_path(path, lang)
    canon = SITE + own
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{esc(SITE + lang_path(path, target))}">\n'
        for code, target in (("en", "en"), ("ko", "ko"), ("x-default", "en"))
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Jaewoo Choi">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canon)}">
{alternates}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/site.css">
{LANG_SCRIPT}</head>
"""


def switch(path, lang):
    """KO/EN switch. path is the English path of the current page."""
    items = []
    for code, label, name in (("en", "EN", "English"), ("ko", "KO", "한국어")):
        cur = ' aria-current="true"' if code == lang else ""
        items.append(
            f'<a href="{esc(lang_path(path, code))}" hreflang="{code}" lang="{code}" '
            f'data-lang="{code}" title="{name}"{cur}>{label}</a>'
        )
    aria = "Language" if lang == "en" else "언어"
    return f'<span class="lang" role="group" aria-label="{aria}">{items[0]}<span aria-hidden="true">/</span>{items[1]}</span>'


def nav(home, lang="en", path="/"):
    t = UI[lang]
    prefix = "" if home else lang_path("/", lang)
    brand = "" if home else f'<a class="brand" href="{lang_path("/", lang)}">Jaewoo Choi</a>\n'
    return f"""<a class="skip" href="#{'glance' if home else 'content'}">{t['skip']}</a>
<header class="topbar">
<div class="bar wrap">
{brand}<nav aria-label="{'Sections' if lang == 'en' else '목차'}">
<a href="{prefix}#work">{t['work']}</a>
<a href="{prefix}#record">{t['record']}</a>
<a href="{prefix}#experience">{t['experience']}</a>
<a href="{prefix}#education">{t['education']}</a>
</nav>
{switch(path, lang)}
</div>
</header>
"""


def clip_label(video, lang):
    return CLIPS[video]["label"] if lang == "en" else KO.CLIP_LABELS[video]


def slot(page, lang="en", slug=None):
    video = page["video"]
    if not video:
        thumb = page.get("thumb")
        if not thumb:
            return ""
        alt = thumb["alt"] if lang == "en" else KO.PAGES[slug]["thumb_alt"]
        return (
            '<div class="slot slot-fig">'
            f'<img src="{thumb["src"]}" alt="{esc(alt)}" width="{thumb["w"]}" height="{thumb["h"]}" loading="lazy">'
            "</div>"
        )
    clip = CLIPS[video]
    label = esc(clip_label(video, lang))
    return (
        '<div class="slot">'
        f'<img src="{clip["poster"]}" alt="{label}" width="{clip["home_w"]}" height="{clip["home_h"]}">'
        f'<video width="{clip["home_w"]}" height="{clip["home_h"]}" muted loop playsinline autoplay preload="metadata" poster="{clip["poster"]}" aria-label="{label}">'
        f'<source src="{clip["home"]}" type="video/mp4">'
        "</video></div>"
    )


# Home intro. Results and deployment status live in the project rows below it,
# so the intro does not repeat them.
INTRO = (
    "AI and robotics engineer deploying computer vision and robotics AI models onto production industrial and field robots. "
    "Across 6D pose estimation, real-time vision, autonomous perception, data pipelines, and imitation learning, "
    "I own the full cycle from model design and training to edge optimization and deployment. "
    "Key outcomes include perception across 300 production robots, a 96.6% auto-labeling cost reduction, "
    "a first-inventor 6D pose patent with 93% task success, and 84.0–93.8% live success at CES 2025."
)

# Monochrome 24x24 paths. GitHub, Kaggle, and LinkedIn are Simple Icons (CC0); Email is an envelope.
ICONS = {
    "Email": "M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z",
    "GitHub": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
    "Kaggle": "M18.825 23.859c-.022.092-.117.141-.281.141h-3.139c-.187 0-.351-.082-.492-.248l-5.178-6.589-1.448 1.374v5.111c0 .235-.117.352-.351.352H5.505c-.236 0-.354-.117-.354-.352V.353c0-.233.118-.353.354-.353h2.431c.234 0 .351.12.351.353v14.343l6.203-6.272c.165-.165.33-.246.495-.246h3.239c.144 0 .236.06.285.18.046.149.034.255-.036.315l-6.555 6.344 6.836 8.507c.095.104.117.208.07.358",
    "LinkedIn": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
}


def contact_icons():
    links = [
        ("Email", f"mailto:{EMAIL}", ""),
        ("GitHub", GITHUB, ' rel="me"'),
        ("Kaggle", KAGGLE, ' rel="me"'),
        ("LinkedIn", LINKEDIN, ' rel="me"'),
    ]
    return "".join(
        f'<a href="{esc(href)}"{rel} aria-label="{name}" title="{name}">'
        f'<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true" focusable="false">'
        f'<path d="{ICONS[name]}"/></svg><span>{name}</span></a>'
        for name, href, rel in links
    )


def below_en():
    return f"""<section id="record">
<h2>Patent and awards</h2>
<ul>
<li>Korean Patent 10-2694987, registered Aug. 2024. Applicant PLAIF. First of 2 inventors. {esc(PATENT_TITLE)} My <a href="{project_href("en", "cad-free-assembly")}">CAD-Free Assembly</a> work is the basis of the patent.</li>
<li>Kaggle UBC-OCEAN: bronze medal, team rank 83/1,326, Jan. 2024.</li>
<li>Kaggle Image Matching Challenge 2022: silver medal, team rank 50/642, June 2022. <a href="{esc(MATCH)}">Code</a>.</li>
<li>Kaggle Happywhale (Whale and Dolphin Identification): bronze medal, team rank 127/1,588, Apr. 2022. <a href="{esc(WHALE)}">Code</a>.</li>
</ul>
</section>
<section id="experience">
<h2>Experience</h2>
<ul>
<li>Daedong AILab, Senior AI Researcher, May 2024–Present.</li>
<li>PLAIF, Computer Vision Engineer, Jan. 2023–Apr. 2024.</li>
<li>FS Solution Co., Ltd., Computer Vision Engineer, May 2022–Dec. 2022.</li>
</ul>
</section>
<section id="education">
<h2>Education</h2>
<ul>
<li>Bachelor of Engineering, Industrial Management Systems Engineering, Seokyeong University, Seoul, Mar. 2016–Aug. 2022. GPA {FACTS['gpa']}. Multidisciplinary major: Big Data.</li>
</ul>
</section>"""


def below_ko():
    t = UI["ko"]
    link = f'<a href="{project_href("ko", "cad-free-assembly")}">CAD-Free Assembly</a>'
    record = [
        esc(KO.RECORD[0]).format(title=esc(PATENT_TITLE), link=link),
        esc(KO.RECORD[1]),
        esc(KO.RECORD[2]).format(code=f'<a href="{esc(MATCH)}">{t["code"]}</a>.'),
        esc(KO.RECORD[3]).format(code=f'<a href="{esc(WHALE)}">{t["code"]}</a>.'),
    ]
    items = lambda rows: "\n".join(f"<li>{row}</li>" for row in rows)
    return f"""<section id="record">
<h2>{t['record']}</h2>
<ul>
{items(record)}
</ul>
</section>
<section id="experience">
<h2>{t['experience']}</h2>
<ul>
{items(esc(x) for x in KO.EXPERIENCE)}
</ul>
</section>
<section id="education">
<h2>{t['education']}</h2>
<ul>
{items(esc(x) for x in KO.EDUCATION)}
</ul>
</section>"""


def tie(text, lang):
    """Keep the last two words together so multi-line headings avoid single-word orphans."""
    if " " not in text:
        return text
    head, last = text.rsplit(" ", 1)
    if lang == "ko":
        return head + "\u00a0" + last
    prev = head.rsplit(" ", 1)[-1]
    if len(prev) + 1 + len(last) <= 22:
        return head + "\u00a0" + last
    return text


def page_copy(slug, lang):
    return PAGES[slug] if lang == "en" else KO.PAGES[slug]


def kv_summary(copy, lang, detail_href=None):
    """Structured Result and Role key-value rows."""
    t = UI[lang]
    link = f' <a class="detail-link" href="{detail_href}">{t["details"]}</a>' if detail_href else ""
    return (
        '<div class="kv-grid">'
        f'<div class="kv-row"><span class="kv-k">{t["result"]}</span><p class="kv-v">{esc(copy["result"])}</p></div>'
        f'<div class="kv-row"><span class="kv-k role-k quiet">{t["role_line"]}</span><p class="kv-v role-v">{esc(copy["role_line"])}{link}</p></div>'
        "</div>"
    )


def home_page(lang="en"):
    t = UI[lang]
    rows = []
    for project in PROJECTS:
        page = PAGES[project["slug"]]
        copy = page_copy(project["slug"], lang)
        group = group_of(project)
        href = project_href(lang, project["slug"])
        kind = "proj" if page["video"] or page.get("thumb") else "proj proj-plain"
        rows.append(
            f'<article class="{kind}" id="{esc(project["slug"])}">'
            f"{slot(page, lang, project['slug'])}"
            '<div class="proj-copy">'
            '<div class="proj-head">'
            f'<h3><a href="{href}">{esc(tie(copy["title"], lang))}</a></h3>'
            f'<span class="org-text quiet">{esc(group["org"])}</span>'
            "</div>"
            f"{kv_summary(copy, lang, href)}"
            "</div></article>"
        )
    intro = INTRO if lang == "en" else KO.INTRO
    below = below_en() if lang == "en" else below_ko()
    body = f"""{head("Jaewoo Choi", t["home_desc"], "/", lang)}
<body>
{nav(True, lang, "/")}
<main class="wrap glance" id="glance">
<div class="who">
<h1>Jaewoo Choi</h1>
<p class="role quiet">AI &amp; Robotics Engineer · Computer Vision · Imitation Learning</p>
<p class="interest">{esc(intro)}</p>
<p class="contacts">{contact_icons()}</p>
</div>
<section class="work" id="work">
<div class="sec-bar"><h2>{t['work']}</h2></div>
{''.join(rows)}
</section>
<div class="below">
{below}
</div>
</main>
{SCRIPT}{SWITCH_SCRIPT}{ANALYTICS_SCRIPT}</body>
</html>
"""
    return harden_html(body)


PHOTOS = {}


def photo(slug, lang="en"):
    item = PHOTOS.get(slug)
    if not item:
        return ""
    label = esc(item["label"] if lang == "en" else KO.PHOTO_LABELS[slug])
    return (
        '<figure class="arch">'
        f'<img src="{item["src"]}" width="{item["w"]}" height="{item["h"]}" alt="{label}">'
        f"<figcaption>{label}</figcaption>"
        "</figure>"
    )


def film(page, lang="en"):
    video = page["video"]
    if not video:
        return ""
    clip = CLIPS[video]
    label = esc(clip_label(video, lang))
    return (
        f'<figure class="film {clip["orient"]}">'
        f'<video width="{clip["full_w"]}" height="{clip["full_h"]}" muted playsinline controls preload="metadata" poster="{clip["poster"]}" aria-label="{label}">'
        f'<source src="{clip["full"]}" type="video/mp4">'
        "</video>"
        "</figure>"
    )


def pager(project, lang="en"):
    t = UI[lang]
    idx = next(i for i, item in enumerate(PROJECTS) if item["slug"] == project["slug"])
    prev = '<span></span>'
    nxt = '<span></span>'

    def label(slug):
        copy = page_copy(slug, lang)
        return esc(copy.get("nav_title", copy["title"]))

    if idx > 0:
        item = PROJECTS[idx - 1]
        prev = (
            f'<a href="{project_href(lang, item["slug"])}">'
            f'<span class="dir quiet">{t["prev"]}</span>'
            f'{label(item["slug"])}</a>'
        )
    if idx + 1 < len(PROJECTS):
        item = PROJECTS[idx + 1]
        nxt = (
            f'<a href="{project_href(lang, item["slug"])}">'
            f'<span class="dir quiet">{t["next"]}</span>'
            f'{label(item["slug"])}</a>'
        )
    return (
        f'<nav class="pager" aria-label="{t["pager"]}">'
        f"{prev}"
        f'<a href="{lang_path("/", lang)}#work">{t["all"]}</a>'
        f"{nxt}"
        "</nav>"
    )


DIAGRAMS = {}


ARCH = {
    ("language-distilled-segmentation", "Initial release: class-name text prompts"): {
        "src": "/assets/figures/open-vocab-initial.png",
        "w": 2560,
        "h": 1130,
        "alt": "Initial release with class-name text prompts: frozen vision and text encoders, with trained vision and text adapters, a multi-scale feature neck, and instance and semantic heads.",
        "caption": "Initial-release architecture.",
    },
    ("language-distilled-segmentation", "Upgrade: caption-trained detector"): {
        "src": "/assets/figures/open-vocab-upgrade.png",
        "w": 2640,
        "h": 1520,
        "alt": "Diagram of the upgrade, a caption-trained open-vocabulary detector. A frozen vision backbone feeds a multi-scale projector and a transformer decoder, whose queries drive mask, box and class heads. Category names pass through a trainable compact text encoder to select queries and score classes. In a training-only branch, object and image captions pass through a frozen teacher text encoder and are aligned with matched queries and pooled image features.",
        "caption": "Upgrade. Solid paths run at inference, where category names are the text input. Dashed paths, including object and image captions, are used only in training.",
    },
}


# Extra sections placed after Method. Raw HTML; harden_html adds the text hyphen handling.
EXTRA_SECTIONS = {
    "smart-farm-rail": """<section>
<h2>1. Rail recognition under fallen\u00a0leaves</h2>
<h3>Problem and cause</h3>
<p>Fallen leaves lie on the floor pipes and cover parts of the rail, including the U-shaped bend at the row entrance. A mask learned from visible rail pixels breaks under every leaf into disconnected pieces and loses the centerline through them.</p>
<h3>Solution</h3>
<p>I designed a lightweight encoder-decoder amodal rail segmentation model that predicts the whole rail, including parts under leaves, reaching IoU [[rail_iou]]. It predicts the visible rail mask first and feeds it back to predict the full amodal mask and centerline.</p>
<figure class="arch"><img src="/assets/figures/smart-farm-rail-amodal.png" width="1036" height="608" loading="lazy" alt="A U-shaped rail bend with leaves on it. Top left: the input frame. Top right: the leaves in yellow over the hidden part of the rail in cyan. Bottom left: the ground-truth full rail in green. Bottom right: the model's amodal prediction in red, continuous through the leaves."><figcaption>A U-shaped bend with leaves on it. Top: input frame, and leaves (yellow) over the hidden rail (cyan). Bottom: ground-truth full rail (green), and the amodal prediction (red).</figcaption></figure>
</section>
<section>
<h2>2. Rail pose for\u00a0docking</h2>
<h3>Problem and cause</h3>
<p>Entry control needs the rail's live position, heading, and gauge relative to the robot because the map holds only a rough location and physical rails shift sideways. At close range, the floor in front of the robot enters the LiDAR blind zone, so the U-bend can drop out of a single scan right before entry.</p>
<h3>Solution</h3>
<p>I accumulated approach LiDAR scans in the odometry frame, merged and thinned them on a voxel grid, and estimated the U-bend apex, centerline position, heading, and gauge from the floor pipe points. Multi-frame consistency locks the rail, and entrance-post tags confirm the target row.</p>
<p>From the estimated rail pose, along-rail distance from the U-bend apex, lateral offset, and heading error are computed and passed in real time to the team's entry controller.</p>
<figure class="arch"><img src="/assets/figures/smart-farm-rail-pose.jpg" width="1280" height="800" loading="lazy" alt="Front camera view of a crop-row entrance with the rail estimate drawn over it: a red dot at the apex of the U-shaped bend, a blue line along the bend and the two legs, a green dotted U drawn with the measured gauge, yellow search bands over the two pipes, and green boxes around tags on the two entrance posts."><figcaption>Rail estimate over a front camera frame. Red dot: U-bend apex. Blue: estimated bend and heading. Green dots: the U drawn with the measured gauge. Yellow: search bands for the two pipe lines. Green boxes: tags on the entrance posts.</figcaption></figure>
</section>
<section>
<h2>3. Interface with entry\u00a0control</h2>
<p>Corridor navigation brings the robot in front of the target row. Once my estimator locks the rail and confirms the entrance-post tags, the team's entry controller uses the live rail pose to roll the robot onto the pipes, verify alignment tolerance at entry, ride the crop row, and exit back to the corridor.</p>
</section>
""",
    "cad-free-assembly": """<section>
<h2>System\u00a0diagram</h2>
<p>The reference RGB-D capture is taken once. At run time, segmentation finds the target region in the 2D camera image, and that region is converted to grayscale before matching.</p>
<figure class="arch"><img src="/assets/figures/cad-free-system.png" width="2600" height="1040" alt="CAD-free assembly system. A reference RGB-D capture is taken once. At run time, segmentation finds the target region in the 2D camera image, and that region is converted to grayscale. LightGlue matches its keypoints to the reference image, and an epipolar filter with essential-matrix RANSAC removes matches that break the two-view geometry. The reference depth turns the remaining matches into 3D-2D matches, and solvePnP with RANSAC gives the metric 6D pose of the part in the live camera frame. A transform chain with the eye-to-hand calibration and the stored reference tool pose gives the target 6D tool pose for robot motion."></figure>
</section>
""",
    "bin-picking": """<section>
<h2>System\u00a0diagram</h2>
<p>Each request starts from one RGB-D frame with color, points, and normals. Before PCA, the masked points are downsampled and filtered by normal direction. A reverse check scores each fit in both directions. Kept poses go back as a ROS action result, and the robot side handles motion.</p>
<figure class="arch"><img src="/assets/figures/bin-picking-system.png" width="2640" height="1320" alt="CAD-based bin picking system. An RGB-D frame goes to an instance segmentation model that segments objects and holes. Hole masks are subtracted from the object masks, and for each object the masked points get an initial pose from PCA. Point-to-point ICP aligns a visible-surface template, built offline from the CAD mesh by hidden-point removal, and a fit check ranks the poses. The kept poses are mapped from the camera frame to the robot base with the eye-to-hand calibration and returned as a ROS action result for robot motion."><figcaption>Only the instance segmentation model is trained. Templates are built offline once per object, one for each pick pose.</figcaption></figure>
</section>
""",
    "strawberry-cultivation": """<section>
<h2>Data collection and SLAM\u00a0pipeline</h2>
<p>Human demonstrations are recorded with a wrist-mounted GoPro on a hand-held UMI gripper covering workspace mapping, gripper calibration, and per-task execution. Camera and IMU intrinsics were calibrated prior to processing.</p>
<p>Using ORB-SLAM3 in monocular-inertial mode, a shared workspace map is built first, and demonstration recordings are localized in parallel against that map in a batch pipeline to recover 6-DoF trajectories.</p>
</section>
<section>
<h2>Episode filtering and\u00a0dataset</h2>
<p>Recovered 3D trajectories undergo manual inspection, gap-based splitting, and automated bad-trajectory filtering to remove tracking dropouts and drift. The curated dataset contains [[trajectories]] 6-DoF trajectories aligned with wrist camera frames and gripper widths per task.</p>
</section>
<section>
<h2>Diffusion Policy architecture and\u00a0training</h2>
<p>Each task uses its own Diffusion Policy conditioned on a short history of wrist camera RGB frames and robot state (relative pose, 6D rotation, and gripper width). A pretrained vision encoder is fine-tuned end-to-end with the action denoising network, which generates future action sequences via iterative DDIM denoising.</p>
<figure class="arch"><img src="/assets/figures/strawberry-policy.png" width="2560" height="1010" alt="Diffusion Policy for the strawberry tasks. Wrist camera RGB frames pass through a fine-tuned pretrained vision encoder to produce visual features, which combine with normalized robot state history in observation conditioning. An action denoising network predicts noise at each step and a DDIM scheduler iteratively denoises initial noise into a 6-DoF pose and gripper action sequence for receding-horizon robot-side post-processing and control."></figure>
<p>Transplanting, flower thinning, and runner handling were trained separately on their respective curated datasets for live deployment.</p>
</section>
<section>
<h2>On-robot\u00a0deployment</h2>
<p>All three tasks ran live at [[ces]] on a 6-axis collaborative arm equipped with an electric gripper and wrist camera. At each control cycle, the policy predicts future target actions from fresh wrist camera frames and robot state, passing them to robot-side post-processing and motion control handled by teammates.</p>
</section>
""",
    "auto-labeling": """<section>
<h2>Auto-labeling\u00a0pipeline</h2>
<p>The pipeline supports both interactive still-image labeling and tracked video mask propagation. A shared vision encoder and feature neck extract frame features once per frame; on still images, prompt-guided decoding refines click prompts into object masks without running video memory tracking. In video, reference-frame masks are carried across subsequent frames under consistent track IDs, with later-frame corrections fed back as updated conditioning frames.</p>
<figure class="arch"><img src="/assets/figures/auto-labeling-system.png" width="2600" height="1540" alt="Auto-labeling system. Top: a vision encoder and feature neck feed prompt-guided mask decoding, and memory attention with a memory bank propagates tracked objects across video frames into post-processing that exports COCO polygons and RLE masks. Bottom: finished labels are captioned in three stages (object, relation, and image captions), reviewed with a second check for uncertain cases, and linked to annotations to train the open-vocabulary detector upgrade."><figcaption>Prompt-guided segmentation and video tracking feed post-processing into COCO polygons and RLE masks, followed by three-stage captioning.</figcaption></figure>
<p>Post-processing resolves object and region overlaps, filters noisy fragments, and exports objects as COCO polygons and regions as RLE masks.</p>
</section>
<section>
<h2>Lightweight distilled\u00a0model</h2>
<p>I developed a lightweight [[distill_params]] student model via vision foundation model distillation, running at [[distill_fps]] on GPU. It compresses reference-frame mask spatial information and propagates masks across frames via memory attention, distilling teacher features in two stages: image first, then video.</p>
</section>
<section>
<h2>Inference and memory\u00a0optimization</h2>
<p>The image and video paths share a single vision encoder and neck with cached image features between clicks, while GPU inference and CPU post-processing run decoupled. To eliminate video-path memory and transfer bottlenecks, I converted the model modules into TensorRT FP16 engines and applied CPU-GPU transfer and memory offload optimizations.</p>
</section>
<section>
<h2>Orchard driving data\u00a0collection</h2>
<p>I recruited [[orchards]] orchards using QGIS analysis and field surveys, securing [[orchard_minutes]] minutes of orchard driving data, and authored [[scenarios]] obstacle and drivable-area scenarios.</p>
</section>
<section>
<h2>Three-stage\u00a0captioning</h2>
<p>Verified instance masks pass through an open-weight vision-language captioning pipeline producing three levels of text: object captions, scene-context relation captions, and whole-image captions. Uncertain cases undergo a second review before linking to annotations for training the caption-trained <a href="/projects/language-distilled-segmentation.html">open-vocabulary VLM</a>.</p>
</section>
""",
}


def arch_figure(slug, label, lang="en"):
    item = ARCH.get((slug, label))
    if not item:
        return ""
    words = item if lang == "en" else KO.ARCH[(slug, label)]
    return (
        '<figure class="arch">'
        f'<img src="{item["src"]}" width="{item["w"]}" height="{item["h"]}" alt="{esc(words["alt"])}">'
        f"<figcaption>{esc(words['caption'])}</figcaption>"
        "</figure>"
    )


def project_page(project, lang="en"):
    page = PAGES[project["slug"]]
    copy = page_copy(project["slug"], lang)
    t = UI[lang]
    method = copy["method"]
    if method and isinstance(method[0], tuple):
        blocks = []
        for i, (label, text) in enumerate(method):
            blocks.append(f"<h3>{esc(tie(label, lang))}</h3>\n<p>{esc(text)}</p>")
            figure = arch_figure(project["slug"], page["method"][i][0], lang)
            if figure:
                blocks.append(figure)
        steps = "\n".join(blocks)
    elif method:
        items = "\n".join(f"<li>{esc(step)}</li>" for step in method)
        steps = f"<ol>\n{items}\n</ol>"
    else:
        steps = ""
    if copy.get("method_after"):
        steps += "\n" + copy["method_after"]
    title = f"{copy['title']}, Jaewoo Choi"
    path = project_href("en", project["slug"])
    extras = EXTRA_SECTIONS if lang == "en" else KO.EXTRA_SECTIONS
    extra = extras.get(project["slug"], "")
    if extra:
        extra = fill(extra.strip()) + "\n"
    result = ""
    if copy["outcome"]:
        result = f"""<section>
<h2>{t['result']}</h2>
<p>{esc(copy["outcome"])}</p>
</section>
"""
    role = ""
    if copy["role"]:
        role = f"""<section>
<h2>{t['role']}</h2>
<p>{esc(copy["role"])}</p>
</section>
"""
    diagrams = DIAGRAMS if lang == "en" else KO.DIAGRAMS
    diagram = diagrams.get(project["slug"], "")
    if diagram:
        diagram = diagram.strip() + "\n"
    method_section = ""
    if diagram or steps:
        method_section = f"""<section>
<h2>{t['method']}</h2>
{diagram}{steps}
</section>
"""
    body = f"""{head(title, copy["desc"], path, lang)}
<body class="page">
{nav(False, lang, path)}
<main id="content">
<header class="page-header">
<p class="meta quiet">{esc(employment(project, lang))}</p>
<h1>{esc(tie(copy["title"], lang))}</h1>
<div class="summary-block">
{kv_summary(copy, lang)}
</div>
</header>
{film(page, lang)}{photo(project['slug'], lang)}
<section>
<h2>{t['problem']}</h2>
<p>{esc(copy["problem"])}</p>
</section>
{role}{method_section}{extra}{result}{pager(project, lang)}
</main>
{SCRIPT}{SWITCH_SCRIPT}{ANALYTICS_SCRIPT}</body>
</html>
"""
    return harden_html(body)


def not_found_page(lang="en"):
    t = UI[lang]
    body = f"""{head(t["missing"], t["missing_body"], "/404.html", lang)}
<body class="page">
{nav(False, lang, "/404.html")}
<main id="content" class="missing">
<h1>{t["missing"]}</h1>
<p>{t["missing_body"]}</p>
<p><a href="{lang_path("/", lang)}">{t["all"]}</a></p>
</main>
{SWITCH_SCRIPT}</body>
</html>
"""
    return harden_html(body)


def write_lang(lang):
    base = ROOT if lang == "en" else ROOT / "ko"
    base.mkdir(exist_ok=True)
    (base / "index.html").write_text(home_page(lang), encoding="utf-8")
    projects = base / "projects"
    projects.mkdir(exist_ok=True)
    keep = set()
    for project in PROJECTS:
        name = project["slug"] + ".html"
        keep.add(name)
        (projects / name).write_text(project_page(project, lang), encoding="utf-8")
    for path in projects.glob("*.html"):
        if path.name not in keep:
            path.unlink()
    (base / "404.html").write_text(not_found_page(lang), encoding="utf-8")


def write_all():
    ko = ROOT / "ko"
    if ko.exists():
        shutil.rmtree(ko)
    write_lang("en")
    if not PUBLISH_KO:
        return
    write_lang("ko")
    from check_parity import compare

    problems = compare()
    if problems:
        shutil.rmtree(ko)
        raise SystemExit("Korean numbers differ from English:\n" + "\n".join(problems))


if __name__ == "__main__":
    write_all()
