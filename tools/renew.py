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
    CADFREE_EQUATIONS,
    BINPICK_EQUATIONS,
    esc,
    tf_html,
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
        "role": "My role",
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
        "home_desc": "Perception engineer building segmentation, point-cloud perception, pose estimation, and manipulation learning for orchard robots and robot arms.",
    },
    "ko": KO.UI,
}

# Short titles and the page sections. Numbers and claims are the CV figures.
# "result" and "role_line" are the one-line result and role shown under the
# title and in the home row. Each fact is stated once per page: "role" holds
# only role detail beyond role_line, and "outcome" only result detail beyond
# "result". An empty "role" or "outcome" leaves that section out.
PAGES = {
    "language-distilled-segmentation": {
        "title": "Open-vocabulary perception and mapping for RT100",
        "nav_title": "RT100 open-vocabulary perception",
        "result": "Deployed and running in the RT100 orchard vehicle's autonomous-driving vision stack on Jetson Orin Nano with TensorRT. The caption-trained upgrade replaced the initial release there.",
        "role_line": "Trained the model and its upgrade, deployed both on RT100, and wrote the occupancy-grid mapping.",
        "desc": "The open-vocabulary vision perception model in the RT100 autonomous-driving vision stack, from its initial release to a caption-trained upgrade, and the occupancy grid built from its instance masks. Runs on Jetson Orin Nano with TensorRT.",
        "video": None,
        "thumb": {
            "src": "/assets/figures/open-vocab-upgrade.png",
            "w": 2042,
            "h": 1267,
            "alt": "Diagram of the upgraded model, a caption-trained open-vocabulary detector.",
        },
        "problem": "RT100, an autonomous orchard vehicle, needs instance masks for objects outside a fixed label set. Those masks then have to become a navigable map on the vehicle.",
        "role": "I pre-trained the initial release on class-name text prompts, then built the upgrade, a caption-trained open-vocabulary detector, which replaced it in the RT100 vision stack. Both were trained on labels from my auto-labeling pipeline.",
        "method": [
            (
                "Initial release: class-name text prompts",
                "With the DINOv3 and SigLIP2 encoders frozen, the image adapter, PAN-FPN neck, text adapter, and instance and semantic heads were pre-trained on multiple datasets. The two heads were trained together on alternating batches. A region-text alignment loss supervised the instance head, which outputs boxes and instance masks. The semantic head classified each pixel against the class-name text embeddings. I added text-prompt inference and fixed-vocabulary conversion, and adapted the model to the orchard domain.",
            ),
            (
                "Why the upgrade",
                "The initial release learned only from class names, and its SigLIP2 text encoder stayed frozen. The upgrade trains its own compact text encoder on object and image captions, which carry richer text than class names. Like the initial release, the upgrade has a mask head, because the occupancy grid needs instance masks.",
            ),
            (
                "Upgrade: caption-trained detector",
                "The upgrade is a query-based transformer detector. Its frozen DINOv3 backbone feeds a multi-scale projector and a three-layer decoder. At inference, the trained compact text encoder embeds any list of category names, and those embeddings select the decoder queries and score each class. The mask head reads the highest-resolution features together with the decoder queries and returns masks at the original image resolution.",
            ),
            (
                "Training the upgrade",
                "Training uses category names, object captions, and image captions. A frozen language teacher, with caption embeddings precomputed offline, aligns the captions with matched queries and pooled image features, and reweights related negatives. Masks are matched and trained with BCE/Dice losses. The captions are used only in training, so they add no inference cost.",
            ),
            (
                "Mapping masks into the occupancy grid",
                "The point cloud is reduced to voxels, and each voxel center is projected into the camera image. Instance-mask-selected point-cloud voxels, plus virtual voxels added from valid anchor depths, are mapped to a navigable occupancy grid (post-processing). Decay lets cells that are no longer observed fade out. Hysteresis keeps a cell from flipping between free and occupied. Cost inflation keeps planned paths clear of obstacle edges. Navigation reads this grid.",
            ),
        ],
        "outcome": "Deployed on production RT100 vehicles on Jetson Orin Nano with TensorRT, where its instance masks feed the occupancy grid that navigation reads.",
    },
    "auto-labeling": {
        "title": "Prompt-guided image and video auto-labeling",
        "nav_title": "Auto-labeling pipeline",
        "result": "Labeling cost is USD 0.036 per image, 96.6% below the USD 1.05 per-image Prolific baseline, which is used only for comparison.",
        "role_line": "Built the prompting, serving, and post-processing around an existing video segmentation model.",
        "desc": "A prompt-guided auto-labeling pipeline for images and video, deployed at Daedong AILab. Labeling cost is USD 0.036 per image, 96.6% below the USD 1.05 per-image Prolific baseline, which is used only for comparison.",
        "video": "auto",
        "problem": "Before this pipeline, segmentation data and region-grounded vision-language data were labeled by hand.",
        "role": "Beyond the labeling tool, I set the label taxonomy, wrote the annotation guidelines, and built the COCO-format training datasets. The three-stage captioning that follows labeling is also my pipeline.",
        "method": [
            "On a still image, clicks and the previous mask refine one object mask.",
            "In video, the same prompts become tracked masks that keep one ID across frames, and a correction on a later frame keeps that ID.",
            "Cleanup removes overlaps and stray pieces, and the labels are saved as COCO polygons and RLE masks.",
            "GPU inference and CPU post-processing run as two services, and the image and video paths share one encoder and neck.",
            "Open-weight vision-language models caption each labeled object, its relation to the image, and the whole image.",
        ],
        "outcome": "The pipeline is deployed at Daedong AILab. Its labels trained the open-vocabulary perception model and its upgrade.",
    },
    "strawberry-cultivation": {
        "title": "Strawberry cultivation tasks",
        "result": "Transplanting 93.8%, flower thinning 87.5%, and runner handling 65% task success over 1,000 work cycles per task in a fixed lab environment. The policies ran live at the CES 2025 booth.",
        "role_line": "Led the vision side, the data pipeline, and Diffusion Policy training for all three tasks.",
        "desc": "Diffusion Policy for three strawberry cultivation tasks, trained on UMI demonstrations. Transplanting 93.8%, flower thinning 87.5%, and runner handling 65% task success over 1,000 work cycles per task in a fixed lab environment. The policies ran live at the CES 2025 booth.",
        "video": "strawberry",
        "problem": "A strawberry cultivation robot has to transplant seedlings, thin flowers, and handle runners. Each task gets its own policy, learned from human demonstrations recorded with a Universal Manipulation Interface (UMI). The UMI is a hand-held gripper with a GoPro on its wrist. The robot carries a GoPro on its wrist too, so the person and the robot see the task from the same kind of view.",
        "role": "My part runs from the raw GoPro recordings to a trained policy for each task. The pipeline is built on the open-source UMI and Diffusion Policy code. On top of it, I added a manual trajectory check and cleaned up the SLAM pipeline. Robot-side post-processing of the policy's actions was not my work.",
        "method": [],
        "outcome": "The three task policies run on the cultivation robot.",
    },
    "cad-free-assembly": {
        "title": "CAD-free assembly",
        "result": "93% task success across 1,000 in-house trials.",
        "role_line": "Built the pose pipeline that turns a 2D camera image into the target 6D tool pose.",
        "desc": "6D tool-pose estimation for robot assembly from a 2D camera, with no CAD model of the part. 93% task success across 1,000 in-house trials. Basis of Korean Patent 10-2694987.",
        "video": "cad",
        "problem": "The robot has to assemble a part that has no CAD model. At run time it has only a 2D camera, so it needs the target 6D tool pose from that image.",
        "role": "I built the pose pipeline, from image matching to the target 6D tool pose. This work is the basis of Korean Patent 10-2694987, on which I am a co-inventor.",
        "method": [
            "Segmentation finds the target region in the live 2D image, and that region is converted to grayscale. LightGlue matches keypoints in the region to keypoints in the image of the stored reference RGB-D capture.",
            "An epipolar filter with essential-matrix RANSAC removes matches that break the two-view geometry. Each remaining match takes its depth from the reference capture, and matches without valid depth are dropped.",
            "solvePnP with RANSAC turns the 3D-2D matches into the metric pose of the part frame O in the live camera frame. Chaining that pose with the eye-to-hand calibration and the stored reference tool pose gives the target 6D tool pose.",
        ],
        "method_after": (
            '<div class="pose-math">'
            + f"<p>Frames: B is the robot base, E the tool, R the camera frame of the reference capture, and C the live camera frame. "
            f"Eye-to-hand calibration gives {tf_html('B', 'R')} and {tf_html('B', 'C')}. "
            "The part has no CAD model, so its frame O is fixed to the part and matches R at capture time.</p>\n"
            + "\n".join(CADFREE_EQUATIONS.split("\n")[:2])
            + "\n<p>Here d<sub>i</sub> is the reference depth in metres at keypoint (u<sub>i</sub>, v<sub>i</sub>), "
            "given in full-image pixel coordinates, and K<sub>R</sub> is the reference camera intrinsic matrix.</p>\n"
            + "\n".join(CADFREE_EQUATIONS.split("\n")[2:])
            + "\n<p>The first line is stored once with the reference capture, "
            "and x<sub>i</sub> is the matched keypoint in the live image. "
            f"The third line gives {tf_html('C', 'O')}, the pose of the part frame O in the live camera frame, "
            "using the live camera intrinsic matrix K<sub>C</sub>.</p>"
            + "</div>"
        ),
        "outcome": "",
    },
    "bin-picking": {
        "title": "CAD-based bin picking",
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
        "method_after": (
            '<div class="pose-math">'
            + "<p>Frames: B is the robot base, C the camera, O the CAD model, and E the tool frame at a pick pose, "
            f"defined on the CAD model as {tf_html('O', 'E')}. "
            f"Eye-to-hand calibration gives {tf_html('B', 'C')}. "
            "P<sub>s</sub> and P<sub>t</sub> are the principal-axis frames of the segmented scene points and of the template.</p>\n"
            + BINPICK_EQUATIONS
            + "\n<p>In the first line, <span class=\"tf\"><sup>O</sup>p<sub>i</sub></span> is a CAD-model surface point kept by hidden-point removal for that pick pose, "
            'and <span class="tf"><sup>E</sup>p<sub>i</sub></span> is the same point in the tool frame. This template is built once per pick pose, offline. '
            "The second line is the PCA initialization, and the third is nearest-neighbour point-to-point ICP started from it, "
            'where <span class="tf"><sup>C</sup>q<sub>j(i)</sub></span> is the segmented point nearest to template point i. '
            "For each segmented object, ICP runs once per pick pose, and the best-scoring fit that passes the fitness and RMSE checks is kept. "
            f"The fourth line maps the kept pose into the robot base frame. E is the tool frame on the end effector, so {tf_html('B', 'E')} goes to the robot side as the target tool pose with no extra offset. "
            "The object pose in the camera frame follows from it and is not estimated separately.</p>"
            + "</div>"
        ),
        "outcome": "",
    },
    "ros-6d-vision": {
        "title": "Eye-to-hand calibration automation",
        "result": "Deployed and in use. Each ROS trigger updates the camera-to-robot calibration and reports its residual error.",
        "role_line": "Built the eye-to-hand calibration automation and its validation node.",
        "desc": "Deployed eye-to-hand calibration automation for a Zivid camera fixed outside the robot: ArUco board capture, a camera-to-robot solve with residual error, and a validation node.",
        "video": None,
        "problem": "A camera fixed outside the robot (eye-to-hand) measures poses in its own frame. The robot needs them in its base frame, so the camera-to-robot transform has to be calibrated and then checked.",
        "role": "",
        "method": [
            "Each ROS trigger captures a Zivid frame of an ArUco board, reads the robot tool pose, and estimates the marker poses with help from the point cloud.",
            "Every new pose pair updates the solution. The camera is fixed outside the robot and the ArUco board is mounted on the end effector, so each capture gives AX = YB. A is the end-effector pose in the robot base frame, B the board pose in the camera frame, X the fixed board pose relative to the end effector, and Y the fixed camera pose in the robot base frame. A batch solver for AX = YB and the OpenCV Park method estimate Y, the camera-to-robot transform. The mean and standard deviation of the residual error are published after each capture.",
            "Captures and pose pairs are saved, so an interrupted session can resume. A stop request writes the final calibration matrix.",
            "A separate validation node loads the saved matrix and reports each marker's position and orientation in the robot base frame.",
        ],
        "outcome": "",
    },
    "license-plate": {
        "title": "License plate recognition",
        "result": "The recognition pipeline is deployed and in use.",
        "role_line": "Built the recognition pipeline.",
        "desc": "Car license plate recognition. Object detection locates the plate, and OCR reads the letters and digits.",
        "video": None,
        "problem": "To read a license plate, the system first has to find the plate in the image.",
        "role": "",
        "method": [
            "A detection model finds the plate.",
            "OCR reads the letters and digits.",
        ],
        "outcome": "",
    },
}

CLIPS = {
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
<link rel="preload" href="/assets/fonts/source-serif-4-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-serif-4-600.woff2" as="font" type="font/woff2" crossorigin>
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
    return f"""<a class="skip" href="#{'glance' if home else 'content'}">{t['skip']}</a>
<header class="bar wrap">
<a href="{prefix}#work">{t['work']}</a>
<a href="{prefix}#record">{t['record']}</a>
<a href="{prefix}#experience">{t['experience']}</a>
<a href="{prefix}#education">{t['education']}</a>
{switch(path, lang)}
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
    "I build perception for robots: image segmentation, point-cloud obstacle mapping, "
    "object pose estimation, and imitation learning for manipulation."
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
        f'<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true" focusable="false">'
        f'<path d="{ICONS[name]}"/></svg></a>'
        for name, href, rel in links
    )


def below_en():
    return f"""<section id="record">
<h2>Patent and awards</h2>
<ul>
<li>Korean Patent 10-2694987, registered Aug. 2024. Applicant PLAIF. Co-inventor. {esc(PATENT_TITLE)} My <a href="{project_href("en", "cad-free-assembly")}">CAD-free assembly</a> work is the basis of the patent.</li>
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
    link = f'<a href="{project_href("ko", "cad-free-assembly")}">CAD-free assembly</a>'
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
    """Korean headings: keep the last two words together so no line holds one word."""
    if lang != "ko" or " " not in text:
        return text
    head, last = text.rsplit(" ", 1)
    return head + "\u00a0" + last


def page_copy(slug, lang):
    return PAGES[slug] if lang == "en" else KO.PAGES[slug]


def lead_lines(copy, lang, tag):
    """The one-line result and the one-line role, each with its label.

    The role paragraph is left open so a caller can append to it (the home
    row adds its "details" link before closing it)."""
    t = UI[lang]
    cls = ' class="lead"' if tag == "p.lead" else ""
    return (
        f'<p{cls}><span class="quiet">{t["result"]}:</span> {esc(copy["result"])}</p>'
        f'<p{cls}><span class="quiet">{t["role_line"]}:</span> {esc(copy["role_line"])}'
    )


def home_page(lang="en"):
    t = UI[lang]
    rows = []
    for project in PROJECTS:
        page = PAGES[project["slug"]]
        copy = page_copy(project["slug"], lang)
        href = project_href(lang, project["slug"])
        kind = "proj" if page["video"] or page.get("thumb") else "proj proj-plain"
        rows.append(
            f'<article class="{kind}" id="{esc(project["slug"])}">'
            f"{slot(page, lang, project['slug'])}"
            '<div class="proj-copy">'
            f'<h2><a href="{href}">{esc(copy["title"])}</a></h2>'
            f"{lead_lines(copy, lang, 'p')}"
            f' <a href="{href}">{t["details"]}</a></p>'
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
<p class="role">Perception Engineer</p>
<p class="interest">{esc(intro)}</p>
<p class="contacts">{contact_icons()}</p>
</div>
<div class="work" id="work">
{''.join(rows)}
</div>
<div class="below">
{below}
</div>
</main>
{SCRIPT}{SWITCH_SCRIPT}</body>
</html>
"""
    return harden_html(body)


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
        f"<figcaption>{label}</figcaption>"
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


DIAGRAMS = {
    "language-distilled-segmentation": """<figure class="flow">
<p class="flow-k">System flow on RT100</p>
<div class="flow-step">
<p class="flow-k">Inputs</p>
<p>RGB image, and a point cloud of the same scene.</p>
</div>
<div class="flow-step">
<p class="flow-k">Open-vocabulary segmentation</p>
<p>Category names are given as text, so the class list can change without retraining.</p>
</div>
<div class="flow-fork">
<div>
<p class="flow-k">Initial release: class-name text prompts</p>
<p>Frozen DINOv3 and SigLIP2 encoders with trained adapters, neck, and heads.</p>
</div>
<div>
<p class="flow-k">Upgrade: caption-trained detector (replaced the initial release)</p>
<p>Frozen DINOv3 backbone, trainable compact text encoder, and a mask head.</p>
</div>
</div>
<div class="flow-step">
<p class="flow-k">Boxes and instance masks</p>
<p>Both releases. The initial release also output semantic masks.</p>
</div>
<div class="flow-step">
<p class="flow-k">Occupancy grid</p>
<p>Instance-mask-selected point-cloud voxels are mapped to the occupancy grid (post-processing).</p>
</div>
<div class="flow-step">
<p class="flow-k">Navigation</p>
<p>Reads the occupancy grid.</p>
</div>
<figcaption>The upgrade kept the same mapping step.</figcaption>
</figure>
""",
    "strawberry-cultivation": """<figure class="flow">
<p class="flow-k">Whole system, per task</p>
<div class="flow-step">
<p class="flow-k">Recording</p>
<p>A person does the task with the hand-held UMI gripper. The GoPro records RGB video and IMU data.</p>
</div>
<div class="flow-step">
<p class="flow-k">Map and trajectories</p>
<p>ORB-SLAM3 visual-inertial SLAM builds a map of the work area, then recovers the gripper trajectory of every demonstration against that map.</p>
</div>
<div class="flow-step">
<p class="flow-k">Episode check</p>
<p>Each trajectory is reviewed by hand. Tracking gaps and short pieces are cut out.</p>
</div>
<div class="flow-step">
<p class="flow-k">Training set</p>
<p>Wrist frames, fingertip poses, and gripper widths go into one dataset per task.</p>
</div>
<div class="flow-step">
<p class="flow-k">Policy</p>
<p>Diffusion Policy outputs a sequence of fingertip poses and gripper widths.</p>
</div>
<div class="flow-step">
<p class="flow-k">Robot side</p>
<p>Robot-side post-processing passes the actions to robot control.</p>
</div>
<figcaption>Each task goes through the same pipeline with its own recordings and gets its own policy.</figcaption>
</figure>
""",
}


ARCH = {
    ("language-distilled-segmentation", "Initial release: class-name text prompts"): {
        "src": "/assets/figures/open-vocab-initial.png",
        "w": 1961,
        "h": 936,
        "alt": "Initial release with class-name text prompts: frozen DINOv3 image and SigLIP2 text encoders, with a trained image adapter, PAN-FPN neck, text adapter, and instance and semantic heads.",
        "caption": "Initial-release architecture.",
    },
    ("language-distilled-segmentation", "Upgrade: caption-trained detector"): {
        "src": "/assets/figures/open-vocab-upgrade.png",
        "w": 2042,
        "h": 1267,
        "alt": "Diagram of the upgrade, a caption-trained open-vocabulary detector. A frozen image encoder feeds a multi-scale projector and a three-layer decoder, whose queries drive mask, box and class heads. Category names pass through a trainable text encoder to select queries and score classes. In a training-only branch, object and image captions pass through a frozen teacher text encoder and are aligned with matched queries and pooled image features.",
        "caption": "Upgrade. Solid paths run at inference, where category names are the text input. Dashed paths, including object and image captions, are used only in training.",
    },
}


# Extra sections placed after Method. Raw HTML; harden_html adds the text hyphen handling.
EXTRA_SECTIONS = {
    "cad-free-assembly": """<section>
<h2>System diagram</h2>
<p>The reference RGB-D capture is taken once. At run time, segmentation finds the target region in the 2D camera image, and that region is converted to grayscale before matching.</p>
<figure class="arch"><img src="/assets/figures/cad-free-system.png" width="2361" height="708" alt="CAD-free assembly system. A reference RGB-D capture is taken once. At run time, segmentation finds the target region in the 2D camera image, and that region is converted to grayscale. LightGlue matches its keypoints to the reference image, and an epipolar filter with essential-matrix RANSAC removes matches that break the two-view geometry. The reference depth turns the remaining matches into 3D-2D matches, and solvePnP with RANSAC gives the metric pose of the part frame O in the live camera frame. A transform chain with the eye-to-hand calibration and the stored reference tool pose gives the target 6D tool pose for robot motion."></figure>
</section>
""",
    "bin-picking": """<section>
<h2>System diagram</h2>
<p>Each request starts from one RGB-D frame with color, points, and normals. Before PCA, the masked points are downsampled and filtered by normal direction. A reverse check scores each fit in both directions. Kept poses go back as a ROS action result, and the robot side handles motion.</p>
<figure class="arch"><img src="/assets/figures/bin-picking-system.png" width="1902" height="1098" alt="CAD-based bin picking system. An RGB-D frame goes to an instance segmentation model that segments objects and holes. Hole masks are subtracted from the object masks, and for each object the masked points get an initial pose from PCA. Point-to-point ICP aligns a visible-surface template, built offline from the CAD mesh by hidden-point removal, and a fit check ranks the poses. The kept poses are mapped from the camera frame to the robot base with the eye-to-hand calibration and returned as a ROS action result for robot motion."><figcaption>Only the instance segmentation model is trained. Templates are built offline once per object, one for each pick pose.</figcaption></figure>
</section>
""",
    "strawberry-cultivation": """<section>
<h2>Recording</h2>
<p>A recording session has three kinds of GoPro video. A mapping video covers the work area, so SLAM can build a map of the scene. A gripper calibration video opens and closes the fingers, which gives the range the finger tags move through. All other videos are task demonstrations, recorded separately for each task.</p>
<p>Marker tags on the fingers stay inside the camera view, and one marker tag lies on the table. Gripper opening comes from the finger tags. The table tag fixes a world frame that every demonstration shares. Side mirrors on the gripper also appear in the GoPro view and show the scene from other angles. Before processing, I calibrated the camera and IMU with existing calibration tooling.</p>
</section>
<section>
<h2>From video to trajectories</h2>
<p>Videos are grouped by camera serial number and start time, and the IMU stream is read out of each GoPro file. ORB-SLAM3, in monocular-inertial mode, first builds and saves a map from the mapping video. Every demonstration is then localized against that saved map, many videos in parallel. In both steps the fingers and side mirrors are masked out of the image, so SLAM features come from the scene only.</p>
</section>
<section>
<h2>Checking and cutting episodes</h2>
<p>The 3D trajectory of each demonstration is plotted and marked valid or invalid by hand, and only valid ones move on. A recording is also dropped when SLAM lost track for too many frames. Inside a kept recording, the trajectory is split wherever tracking drops out, and pieces that are too short are thrown away.</p>
<p>For every frame that remains, the camera pose is shifted to the fingertip by a fixed offset and expressed in the table-tag frame. The gripper width comes from the positions of the finger tags, mapped through the range from the calibration video and resampled to the video frame times. Each episode then has a wrist image, a fingertip pose, and a gripper width on one time axis.</p>
</section>
<section>
<h2>Training set</h2>
<p>Every frame has the gripper body masked out, but the side mirrors stay in, so the policy also sees the mirror views. Frames are resized to the policy input, compressed, and written with the poses and widths into one replay buffer per task. A small share of episodes is held out for validation.</p>
</section>
<section>
<h2>Model structure</h2>
<p>The policy is Diffusion Policy. It looks at a short history of wrist frames and robot state. Robot state here means the fingertip pose relative to the current pose, the rotation relative to the start of the episode, and the gripper width. Rotations use a 6D representation.</p>
<p>The image encoder is a CLIP-pretrained ViT, fine-tuned together with the policy, and attention pooling turns each frame into one feature. Image features and robot state form the global conditioning of a 1D U-Net denoiser. Starting from a noisy action sequence, the denoiser removes noise over repeated DDIM steps. Its output is a short sequence of future fingertip poses, relative to the current pose, each with a gripper width.</p>
<figure class="arch"><img src="/assets/figures/strawberry-policy.png" width="1927" height="614" alt="Diffusion Policy for the strawberry tasks. RGB frames go through a trained image encoder, a CLIP-pretrained ViT, to RGB features. RGB features and robot state form the global conditioning of a trained denoising network, which turns a noisy action sequence into an action sequence over repeated denoising steps. The action sequence goes to the robot side."></figure>
</section>
<section>
<h2>Training</h2>
<p>Transplanting, flower thinning, and runner handling were recorded and trained separately with the same pipeline. Training uses random crops and color jitter on the frames, and the averaged (EMA) weights are the ones used on the robot.</p>
</section>
<section>
<h2>Running on the robot</h2>
<p>The robot is one 6-axis collaborative arm with an electric gripper and a wrist GoPro, and all three tasks run on that one arm and gripper. An operator moves the arm to a start pose and hands control to the policy with a key press, and can take it back the same way. Each cycle, the newest frames and robot state are put into the relative form used in training, and the policy predicts an action sequence. Relative poses are then turned back into target poses for the arm. Only the steps that still lie in the future are sent, with timestamps, and the next prediction starts from fresh observations. Robot-side post-processing, which includes keeping the fingers above the table, handles the targets before they reach robot control.</p>
</section>
""",
    "auto-labeling": """<section>
<h2>Model structure</h2>
<p>The pipeline uses an existing prompt-guided video segmentation model. An image encoder and neck turn each frame into features, and a mask decoder turns point or mask prompts into mask logits. For video, a memory path stores each tracked mask and carries it to later frames.</p>
<figure class="arch"><img src="/assets/figures/auto-labeling-system.png" width="2062" height="1516" alt="Auto-labeling system. Top: an image encoder and neck feed point- and mask-prompt decoding, and memory attention with a memory bank carries tracked objects between frames. Mask logits go to a CPU service that writes COCO polygons and RLE masks. Bottom: the finished labels are captioned in three stages, an object caption per mask, a relation caption of each mask in the image, and an image caption. Captions are checked, with a second review for unsure cases, and linked to the instance annotations. Object and image captions feed training of the caption-trained upgrade of the open-vocabulary detector. Relation captions are stored with the labels and not used in that training."><figcaption>The GPU service runs the model, and a CPU service turns its mask logits into COCO polygons and RLE masks.</figcaption></figure>
<p>The model runs as TensorRT engines from an existing open-source export, split into separate graphs. For sparse memory attention, I reimplemented token pruning, with the model weights unchanged.</p>
</section>
<section>
<h2>Image labeling</h2>
<p>A still image has no past frames, so the memory encoder and object pointer are not used. I extracted a subgraph of the point-prompt decoder that keeps only the mask, object score and IoU outputs. Its operators and weights are the same as in the video graph. The encoder and neck run once per image. The first click goes to a first-click decoder. Each later click goes to a refine decoder together with all earlier clicks and the previous mask logits, which act as a mask prompt.</p>
</section>
<section>
<h2>Video labeling</h2>
<p>On the first frame, region classes such as ground are first trimmed by the union of object masks, so tracking never starts from overlapping labels. The existing labels are then resized to the model input, turned into mask logits and entered as conditioning frames. Clicks go on top as point prompts, and a new object must start with a positive click. While an annotator is still clicking on a frame, intermediate masks are not written to memory; only the final mask is encoded and stored. A correction on a later frame is added the same way, as a new conditioning frame with the same track ID.</p>
</section>
<section>
<h2>Outputs</h2>
<p>Mask logits are filled at low resolution, then upsampled and turned into binary masks. Cleanup keeps objects and region classes from overlapping and gives small stray islands of a region class to their neighbors. It also removes overlapping duplicates of one object class. Pieces disconnected from every positive click are dropped. Objects are saved as COCO polygons and region classes as masks.</p>
</section>
<section>
<h2>Serving</h2>
<p>The image and video paths share one encoder and neck on the GPU. Image features stay cached on the GPU between clicks, and so does the previous mask. GPU inference and CPU post-processing run as two separate services.</p>
</section>
<section>
<h2>Captioning after labeling</h2>
<p>The captions come in three stages:</p>
<ul>
<li>Each mask got a caption of the object it covers.</li>
<li>Each mask also got a relation caption that places it within the image.</li>
<li>The whole image got a caption of its own.</li>
</ul>
<p>Captions are checked, and unsure cases get a second review. Verified captions are linked to the instance annotations.</p>
<p>The caption-trained upgrade of the <a href="/projects/language-distilled-segmentation.html">open-vocabulary model</a> trains on the object and image captions. It does not use the relation captions, which are stored with the labels.</p>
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
        extra = extra.strip() + "\n"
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
    body = f"""{head(title, copy["desc"], path, lang)}
<body class="page">
{nav(False, lang, path)}
<main id="content">
<h1>{esc(tie(copy["title"], lang))}</h1>
<p class="meta">{esc(employment(project, lang))}</p>
{lead_lines(copy, lang, "p.lead")}</p>
{film(page, lang)}
<section>
<h2>{t['problem']}</h2>
<p>{esc(copy["problem"])}</p>
</section>
{role}<section>
<h2>{t['method']}</h2>
{diagram}{steps}
</section>
{extra}{result}{pager(project, lang)}
</main>
{SCRIPT}{SWITCH_SCRIPT}</body>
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
