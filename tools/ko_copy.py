"""Korean copy for /ko/. Same keys as the English data in renew.py.

Numbers are not typed here. Every figure comes from build_site.FACTS through
{placeholders}, and renew.write_all() fails the build if a Korean page and its
English pair do not carry the same numbers.
"""

from build_site import FACTS


def F(text):
    return text.format_map(FACTS)


G1 = "첫 배포: class-name text prompt"
G2 = "업그레이드: caption으로 학습한 detector"

UI = {
    "skip": "본문으로 건너뛰기",
    "work": "작업",
    "record": "특허와 수상",
    "experience": "경력",
    "education": "학력",
    "details": "자세히",
    "problem": "문제",
    "role": "역할",
    "role_line": "역할",
    "method": "방법",
    "result": "결과",
    "prev": "이전",
    "next": "다음",
    "all": "전체 작업",
    "pager": "인접 프로젝트",
    "code": "코드",
    "present": "현재",
    "missing": "페이지를 찾을 수 없습니다",
    "missing_body": "이 주소는 사이트에 없습니다.",
    "home_desc": "컴퓨터 비전과 로보틱스 AI 모델을 실제 산업·현장 로봇에 적용해 온 AI·로보틱스 엔지니어입니다. 6D Pose 추정과 실시간 비전 인식부터 자율주행 Perception, 데이터 파이프라인, 로봇 모방학습까지 모델 설계·학습·경량화·현장 탑재를 일관되게 맡아 왔습니다. 300대 양산 로봇 인식 모델, Auto-Labeling 단가 96.6% 절감, 6D Pose 제1발명자 특허와 93% 성공률, CES 2025 시연 84.0~93.8%를 기록했습니다.",
}

INTRO = (
    "컴퓨터 비전과 로보틱스 AI 모델을 실제 산업·현장 로봇에 적용해 온 AI·로보틱스 엔지니어입니다. "
    "6D Pose 추정과 실시간 비전 인식부터 자율주행 Perception, 데이터 파이프라인, 로봇 모방학습까지 "
    "모델 설계·학습·경량화·현장 탑재를 일관되게 맡아 왔습니다. "
    "300대 양산 로봇 인식 모델, Auto-Labeling 단가 96.6% 절감, 6D Pose 제1발명자 특허와 93% 성공률, CES 2025 시연 84.0~93.8%를 기록했습니다."
)

WHEN = {
    "daedong": "2024년 5월–현재",
    "plaif": "2023년 1월–2024년 4월",
    "fs": "2022년 5월–2022년 12월",
}

RECORD = [
    F("한국 등록 특허 {patent}, 2024년 8월 등록. 출원인 PLAIF. 발명자 2인 중 제1발명자. {{title}} 제 {{link}} 작업이 이 특허의 기반입니다."),
    "Kaggle UBC-OCEAN: 동메달, 팀 순위 83/1,326, 2024년 1월.",
    "Kaggle Image Matching Challenge 2022: 은메달, 팀 순위 50/642, 2022년 6월. {code}",
    "Kaggle Happywhale (Whale and Dolphin Identification): 동메달, 팀 순위 127/1,588, 2022년 4월. {code}",
]

EXPERIENCE = [
    "Daedong AILab, Senior AI Researcher, 2024년 5월–현재.",
    "PLAIF, Computer Vision Engineer, 2023년 1월–2024년 4월.",
    "FS Solution Co., Ltd., Computer Vision Engineer, 2022년 5월–2022년 12월.",
]

EDUCATION = [
    F("서경대학교 산업경영시스템공학과 공학사, 서울, 2016년 3월–2022년 8월. 학점 {gpa}. 연계·융합전공: Big Data."),
]

CLIP_LABELS = {
    "rail": "온실 바닥 파이프에 정렬해 작물 열로 진입하는 Smart Farm 예찰 로봇(왼쪽)과 동기화된 3D LiDAR point cloud 시각화(오른쪽).",
    "rt100": "들판을 주행하는 RT-100 제초형·운반형 로봇. 영상 출처는 Daedong TV YouTube 채널입니다.",
    "auto": "Labeling 도구에 띄운 과수원 video. Mask가 다음 frame으로 이어집니다.",
    "strawberry": "CES 2025 부스의 딸기 재배 작업.",
    "cad": "Gripper를 단 robot arm이 fixture 위에서 부품을 조립하고, 스탠드에 고정한 camera가 이를 봅니다.",
    "bin": "CAD-based bin picking 중인 cobot arm.",
}

PAGES = {
    "smart-farm-rail": {
        "title": "Smart Farm 예찰 로봇",
        "nav_title": "Smart Farm 예찰 로봇",
        "result": F("Amodal rail segmentation 모델은 IoU {rail_iou}를 기록했습니다. LiDAR point cloud로 구한 rail pose는 팀의 진입 제어기로 실시간으로 넘어갑니다."),
        "role_line": "낙엽 가림 대응 Amodal 레일 세그멘테이션 모델과 도킹용 실시간 LiDAR rail pose 추정을 맡았습니다. 진입·주행 제어는 팀원 담당입니다.",
        "desc": F("Daedong AILab Smart Farm 예찰 로봇의 레일 인식입니다. 낙엽에 가려도 레일 모양을 유지하는 amodal rail segmentation과, docking에 쓰는 LiDAR point cloud 기반 실시간 rail pose를 다룹니다. Amodal rail segmentation 모델은 IoU {rail_iou}를 기록했습니다."),
        "problem": "Daedong AILab의 Smart Farm 예찰 로봇은 온실에서 작물을 촬영합니다. 콘크리트 통로는 mecanum wheel로 달리고, 작물 열 입구에서 바닥 파이프 한 쌍 위로 올라가 열 안쪽까지 주행합니다. 두 파이프는 통로 쪽 끝에서 U자로 이어지며, 지도에는 대략적인 위치만 있고 실제 레일은 옆으로 밀려 있어 진입 직전 실시간 레일 위치와 방향이 필요합니다.",
        "role": "",
        "method": [],
        "outcome": "",
    },
    "language-distilled-segmentation": {
        "title": "RT-100 자율주행 운반·제초 로봇",
        "nav_title": "RT-100 자율주행 운반·제초 로봇",
        "result": F("양산 RT-100 로봇 {rt100_units}대 전부(운반형·제초형)에 배포했습니다. Caption으로 학습한 open-vocabulary 모델은 LVIS Mask AP {lvis_ap}를 기록했습니다."),
        "role_line": "Open-vocabulary 인식 모델을 개발하고 배포용 closed-vocabulary 모델로 Fine-Tuning해 RT-100에 올렸으며, occupancy grid mapping을 구현했습니다.",
        "desc": F("RT-100 자율주행 vision stack의 open-vocabulary perception model입니다. 첫 배포부터 caption 학습 업그레이드, 배포용 closed-vocabulary fine-tuning, instance mask로 만든 occupancy grid까지 다룹니다. 양산 RT-100 로봇 {rt100_units}대 전부에 임베디드 엣지 GPU와 TensorRT로 배포했습니다."),
        "thumb_alt": "업그레이드한 모델(caption으로 학습한 open-vocabulary detector)의 구조도.",
        "problem": "과수원용 자율주행 운반·제초 로봇 RT-100은 개발 단계에서 고정된 클래스 목록 밖의 객체까지 instance mask로 잡는 open-vocabulary 인식을 목표로 했습니다. 양산 배포 시에는 모델을 closed-vocabulary로 전환하고, 예측한 마스크를 주행 가능한 occupancy grid로 변환합니다.",
        "role": F("초기 {rgbd_ch}-channel RGB-D CNN, 클래스명 기반 open-vocabulary VLM, caption 학습 transformer 업그레이드까지 세 세대의 장애물 탐지 모델을 차례로 개발했습니다. 두 open-vocabulary 모델 모두 제 auto-labeling 파이프라인이 생성한 라벨로 학습했습니다."),
        "method": [
            (
                G1,
                "고정된 vision·text encoder 위에 경량 vision·text adapter, multi-scale feature neck, instance·semantic dual head를 여러 데이터셋으로 사전학습했습니다. 두 head를 함께 학습해 instance head는 region-text alignment로 박스와 instance mask를, semantic head는 픽셀별 클래스명 text embedding 비교로 분할 마스크를 출력합니다. 과수원 배포를 위해 text-prompt 추론과 closed-vocabulary 변환을 구현했습니다.",
            ),
            (
                "업그레이드가 필요했던 이유",
                "첫 배포 모델은 고정된 text encoder로 짧은 클래스명만 학습한다는 제약이 있었습니다. 업그레이드 모델은 보다 풍부한 object·image caption으로 자체 compact text encoder를 학습하며, 하위 occupancy mapping을 위해 mask head를 유지했습니다.",
            ),
            (
                G2,
                "업그레이드 모델은 고정된 vision backbone 뒤에 multi-scale projector와 transformer decoder를 결합한 query-based transformer detector입니다. 추론 시 학습된 compact text encoder가 임의의 카테고리 목록을 임베딩해 decoder query를 선택하고 클래스 점수를 매기며, mask head는 고해상도 feature와 decoder query로 원본 해상도 마스크를 복원합니다.",
            ),
            (
                "업그레이드 학습",
                "카테고리명, object caption, image caption을 함께 학습에 사용합니다. 오프라인으로 caption 임베딩을 미리 계산해 둔 고정 language teacher가 마스크 학습과 함께 caption 표현을 매칭된 query 및 pooled image feature와 정렬합니다. Caption 분기는 학습 시에만 동작하므로 추론 비용이 늘지 않습니다.",
            ),
            (
                "배포용 closed-vocabulary fine-tuning",
                "배포 전에는 사전학습한 두 open-vocabulary 모델에서 text encoder를 제거하고 과수원 데이터로 closed-vocabulary Fine-Tuning을 수행해 도메인에 맞췄습니다. 초기 CNN을 포함한 세 세대 모델을 TensorRT로 변환해 운반형·제초형 로봇에 순차 탑재했습니다.",
            ),
            (
                "Mask를 occupancy grid로",
                "RGB-D point cloud를 voxel로 줄여 각 voxel 중심을 카메라 이미지에 투영합니다. Instance mask로 선택한 voxel을 주행 가능한 3D occupancy grid에 반영하고, 시간적 필터링과 장애물 경계 여유 확보를 거쳐 경로 계획에 전달합니다.",
            ),
        ],
        "outcome": "양산 RT-100 차량의 임베디드 엣지 GPU에 TensorRT로 배포되어, instance mask 기반 occupancy grid를 주행 스택에 실시간 제공합니다.",
    },
    "auto-labeling": {
        "title": "Auto-Labeling · 데이터 수집",
        "nav_title": "Auto-Labeling · 데이터 수집",
        "result": F("외주·크라우드소싱 대비 이미지당 라벨링 단가를 {cost_cut} 절감했고, 비디오 경로의 GPU 메모리를 {vram_before}에서 {vram_after}로 줄였습니다."),
        "role_line": F("프로젝트를 리드하며 {distill_params} 경량 모델({distill_fps})을 증류 개발하고, prompting·TensorRT FP16 추론·후처리 파이프라인을 구축했습니다. Serving과 배포는 Backend 팀이 맡았습니다."),
        "desc": F("Daedong AILab에 배포한 image·video용 prompt 기반 auto-labeling 파이프라인과 경량 증류 모델입니다. 외주·크라우드소싱 대비 이미지당 라벨링 단가를 {cost_cut} 절감했습니다."),
        "problem": "이 파이프라인 도입 전에는 과수원 세그멘테이션 데이터와 영역 기반 vision-language 데이터를 수작업으로 라벨링해 대규모 데이터 반복 구축에 많은 비용과 시간이 들었습니다.",
        "role": "추론 파이프라인과 경량 증류 모델 개발 외에도 라벨 택소노미 정의, 어노테이션 가이드 작성, 과수원 섭외·데이터 확보, 세 단계 캡셔닝 파이프라인 구축을 맡았습니다.",
        "method": [
            "클릭 프롬프트로 정지 이미지 마스크를 정교화하고 비디오 프레임 간 동일 track ID로 전파하며, 후처리를 거쳐 COCO polygon과 RLE mask로 저장합니다.",
            "Vision foundation teacher의 feature를 이미지→비디오 두 단계로 증류하고, reference frame 마스크의 공간 정보를 압축·저장해 memory attention으로 전파하는 경량 student 모델을 개발했습니다.",
            "TensorRT FP16 변환, 이미지·비디오 공유 encoder, CPU-GPU 전송과 메모리 offload 최적화로 비디오 추론 병목과 메모리를 개선했습니다.",
        ],
        "outcome": "Daedong AILab 사내에 배포되어 RT-100 open-vocabulary 모델 두 세대의 학습 데이터를 구축했습니다.",
    },
    "strawberry-cultivation": {
        "title": "CES 2025 딸기 재배 로봇",
        "result": F("Diffusion Policy 성공률은 transplanting {transplant}, flower thinning {thinning}, runner handling {runner}입니다. {ces} 부스에서도 policy가 로봇에서 실제로 돌아갔습니다."),
        "role_line": "세 작업 모두 비전 파트, data pipeline, Diffusion Policy 학습을 이끌었습니다.",
        "desc": F("UMI 시연으로 학습한 딸기 재배 작업 세 가지의 Diffusion Policy입니다. 성공률은 transplanting {transplant}, flower thinning {thinning}, runner handling {runner}입니다. {ces} 부스에서도 policy가 로봇에서 실제로 돌아갔습니다."),
        "problem": "딸기 재배 로봇은 모종 이식(transplanting), 꽃 솎기(flower thinning), 런너 정리(runner handling)를 수행합니다. 작업별 policy는 손목에 GoPro를 단 휴대형 그리퍼(UMI)로 기록한 사람 시연에서 학습하며, 로봇 손목에도 같은 시점의 GoPro를 장착합니다.",
        "role": "공개 UMI·Diffusion Policy 코드를 바탕으로 원본 GoPro 녹화부터 작업별 policy 학습까지 맡았습니다. 수동 trajectory 검수, 불량 trajectory 자동 필터링, SLAM 파이프라인 정리를 추가했으며, 로봇 측 액션 후처리는 팀원이 담당했습니다.",
        "method": [],
        "outcome": "",
    },
    "cad-free-assembly": {
        "title": "CAD-Free Assembly",
        "result": F("사내 시험 {trials}회에서 task success {cad_success}를 기록했습니다."),
        "role_line": "2D camera image에서 목표 6D tool pose를 구하는 pose pipeline을 만들었습니다.",
        "desc": F("부품 CAD model 없이 2D camera로 robot assembly용 6D tool pose를 추정합니다. 사내 시험 {trials}회에서 task success {cad_success}를 기록했고, 한국 특허 {patent}의 기반이 됐습니다."),
        "problem": "CAD model이 없는 부품을 로봇이 조립해야 합니다. 실행 중에는 2D camera만 쓸 수 있으므로, 그 이미지에서 목표 6D tool pose를 구해야 합니다.",
        "role": F("이미지 매칭부터 목표 툴 프레임 변환까지 6D pose 파이프라인 전체를 구축했습니다. 이 작업은 한국 등록 특허 {patent}의 기반이며 발명자 2인 중 제1발명자입니다."),
        "method": [
            "Segmentation으로 실시간 2D image에서 대상 영역을 찾고, 이 영역을 grayscale로 바꿉니다. LightGlue가 이 영역의 keypoint를 미리 저장한 reference RGB-D capture의 image keypoint와 matching합니다.",
            "Essential-matrix RANSAC을 쓰는 epipolar filter가 two-view geometry에 맞지 않는 match를 지웁니다. 남은 match는 reference capture에서 depth를 가져오고, 유효한 depth가 없는 match는 버립니다.",
            "solvePnP와 RANSAC이 3D-2D match에서 현재 camera frame 기준 부품의 metric 6D pose를 구합니다. 이 pose를 eye-to-hand calibration, 저장된 reference tool pose와 이어 목표 6D tool pose를 얻습니다.",
        ],
        "outcome": "",
    },
    "bin-picking": {
        "title": "CAD-Based Bin Picking",
        "result": F("부품 다섯 종을 빈 용기로 옮기는 사내 고정 환경 시험 {trials}회에서 task success {bin_success}를 기록했습니다."),
        "role_line": "Instance segmentation 모델을 학습하고 CAD template 정렬 단계를 구현했습니다.",
        "desc": F("CAD geometry를 아는 부품을 위한 RGB-D bin picking입니다. 부품 다섯 종, 사내 고정 환경 시험 {trials}회에서 task success {bin_success}를 기록했습니다."),
        "problem": "로봇이 CAD geometry를 아는 부품을 bin에서 집어 올리려면 RGB-D 이미지에서 각 부품의 pick pose를 추정해야 합니다.",
        "role": "",
        "method": [
            "Instance segmentation 모델에 가려지지 않은 객체 클래스와 hole 클래스를 따로 두고, 객체 마스크에서 hole 마스크를 뺀 영역으로 point cloud를 분할합니다.",
            "CAD 모델의 pick pose마다 hidden-point removal로 visible-surface template을 해당 툴 프레임 기준으로 미리 생성해 두고, PCA 초기 정렬과 point-to-point ICP로 분할된 포인트에 정합합니다.",
            "Registration fitness가 낮거나 inlier RMSE가 높은 후보는 제외합니다. 객체별 최고 점수 pick pose를 선정해 전체 순위를 매긴 뒤 eye-to-hand calibration으로 robot base frame으로 변환합니다.",
        ],
        "outcome": "",
    },
    "ros-6d-vision": {
        "title": "Eye-to-Hand Calibration 자동화",
        "result": "현장에 단일 실행 파일로 배포되어 쓰이고 있습니다. ROS trigger마다 camera-to-robot calibration을 갱신하고 residual error를 보고합니다.",
        "role_line": "Eye-to-hand calibration 자동화와 validation node를 구현했습니다.",
        "desc": "로봇 밖에 고정한 Zivid camera용으로 배포한 eye-to-hand calibration 자동화입니다. ArUco board 촬영, residual error를 보고하는 camera-to-robot 계산, validation node로 구성됩니다.",
        "problem": "로봇 밖에 고정된 카메라(eye-to-hand)는 자체 좌표계 기준으로 포즈를 측정합니다. 로봇은 base frame 기준 포즈가 필요하므로 카메라-로봇 변환 행렬을 캘리브레이션하고 검증해야 합니다.",
        "role": "",
        "method": [
            "ROS trigger가 들어올 때마다 Zivid로 ArUco board를 촬영하고, 로봇 tool pose를 읽어 point cloud와 함께 마커 포즈를 추정합니다.",
            "새 포즈 쌍이 추가될 때마다 외부 고정 카메라와 end-effector 장착 ArUco board 간의 hand-eye calibration을 batch solver와 OpenCV Park method로 풀어 camera-to-robot 변환 행렬을 갱신하고, 촬영마다 residual error의 평균과 표준편차를 publish합니다.",
            "촬영 이미지와 포즈 쌍을 저장해 중단된 세션을 이어서 진행할 수 있으며, 종료 요청 시 최종 calibration 행렬을 파일로 기록합니다.",
            "별도 validation node가 저장된 행렬을 불러와 각 마커의 robot base frame 기준 위치와 자세를 검증합니다.",
        ],
        "outcome": "",
    },
    "license-plate": {
        "title": "차량 번호판 인식",
        "result": "실시간 인식 pipeline은 현장에 배포되어 쓰이고 있습니다.",
        "role_line": "실시간 번호판 detection·OCR pipeline을 설계하고 학습·최적화했습니다.",
        "desc": "현장 적용을 위해 object detection과 OCR을 결합한 실시간 차량 번호판 인식 파이프라인입니다.",
        "problem": "현장 영상에서 다양한 각도와 조명 조건의 차량 번호판을 실시간으로 검출하고 판독해야 합니다.",
        "role": "",
        "method": [
            "실시간 영상에서 번호판 영역을 검출하는 object detection 모델을 설계·학습했습니다.",
            "검출 영역을 OCR 모델과 연결하고 현장 환경에 맞춰 전체 추론 파이프라인을 최적화해 적용했습니다.",
        ],
        "outcome": "",
    },
}

DIAGRAMS = {}

# Same images as English. Keyed by the English method label so the figure lands in the same place.
ARCH = {
    ("language-distilled-segmentation", "Initial release: class-name text prompts"): {
        "alt": "첫 배포 모델(class-name text prompt): 고정된 vision·text encoder, 학습하는 vision·text adapter, multi-scale feature neck, instance head와 semantic head.",
        "caption": "첫 배포 모델의 구조.",
    },
    ("language-distilled-segmentation", "Upgrade: caption-trained detector"): {
        "alt": F("업그레이드한 모델(caption으로 학습한 open-vocabulary detector)의 구조도. 고정된 vision backbone 뒤에 multi-scale projector와 transformer decoder가 붙고, decoder query가 mask head, box head, class head로 이어집니다. Category name은 학습 가능한 compact text encoder를 거쳐 query를 고르고 class 점수를 매깁니다. 학습 때만 쓰는 branch에서는 object caption과 image caption이 고정된 teacher text encoder를 거쳐 matched query, pooled image feature와 정렬됩니다."),
        "caption": "업그레이드한 모델. 실선 경로는 inference에 쓰이며, 이때 text 입력은 category name입니다. Object caption과 image caption을 포함한 파선 경로는 학습 때만 쓰입니다.",
    },
}

EXTRA_SECTIONS = {
    "smart-farm-rail": """<section>
<h2>1. 낙엽에 가린 레일\u00a0인식</h2>
<h3>문제와 원인</h3>
<p>바닥 파이프 위에 낙엽이 떨어져 열 입구 U자 구간을 포함한 레일 일부를 가립니다. 보이는 픽셀만으로 학습한 마스크는 낙엽마다 구멍이 뚫려 레일이 여러 조각으로 끊어지고 중심선도 잃게 됩니다.</p>
<h3>해결</h3>
<p>낙엽 아래까지 레일 전체를 예측하는 경량 encoder-decoder 기반 amodal rail segmentation 모델을 설계해 IoU [[rail_iou]]를 기록했습니다. 먼저 보이는 레일 마스크를 예측한 뒤 이를 다시 입력해 전체 amodal 마스크와 레일 중심선을 출력합니다.</p>
<figure class="arch"><img src="/assets/figures/smart-farm-rail-amodal.png" width="1036" height="608" loading="lazy" alt="낙엽이 덮인 U자 레일 구간. 왼쪽 위는 입력 frame, 오른쪽 위는 노란색 낙엽과 그 밑에 가린 하늘색 레일, 왼쪽 아래는 초록색 정답 레일 전체, 오른쪽 아래는 낙엽을 지나 끊기지 않는 빨간색 amodal 예측입니다."><figcaption>낙엽이 덮인 U자 구간. 위: 입력 frame, 가린 레일(하늘색) 위의 낙엽(노란색). 아래: 정답 레일 전체(초록색), amodal 예측(빨간색).</figcaption></figure>
</section>
<section>
<h2>2. Docking용 rail\u00a0pose</h2>
<h3>문제와 원인</h3>
<p>진입 제어기에는 로봇 기준 레일의 실시간 위치·방향·궤간이 필요하지만 지도에는 대략적인 위치만 있고 실제 레일은 옆으로 밀려 있습니다. 또한 근접 구간에서는 로봇 바로 앞 바닥이 LiDAR 사각지대에 들어가 단일 스캔에서 U자 구간이 빠질 수 있습니다.</p>
<h3>해결</h3>
<p>접근 구간의 LiDAR 스캔을 odometry frame으로 누적 병합하고 voxel grid로 솎은 뒤, 바닥 파이프 포인트에서 U자 꼭짓점, 중심선 위치·방향, 궤간을 추정했습니다. 여러 프레임의 일관성으로 레일을 고정하고 입구 기둥 태그로 목표 열을 검증했습니다.</p>
<p>추정된 레일 포즈로부터 U자 꼭짓점 기준 진행 방향 거리, 횡방향 오차, 방향 오차를 계산해 팀의 진입 제어기에 실시간 전달합니다.</p>
<figure class="arch"><img src="/assets/figures/smart-farm-rail-pose.jpg" width="1280" height="800" loading="lazy" alt="작물 열 입구를 찍은 전면 camera 화면 위의 레일 추정. U자 꼭짓점의 빨간 점, U자 구간과 두 다리를 따라가는 파란 선, 잰 궤간으로 그린 초록 점선 U, 두 파이프 위의 노란 탐색 띠, 입구 기둥 두 개의 tag를 감싼 초록 상자가 있습니다."><figcaption>전면 camera frame 위의 레일 추정. 빨간 점: U자 꼭짓점. 파란 선: 추정한 U자 구간과 방향. 초록 점선: 잰 궤간으로 그린 U. 노란 띠: 두 파이프 선의 탐색 범위. 초록 상자: 입구 기둥 tag.</figcaption></figure>
</section>
<section>
<h2>3. 진입 제어\u00a0연동</h2>
<p>통로 주행으로 목표 열 앞에 도착한 뒤, 제 추정기가 레일을 고정하고 입구 기둥 태그를 확인하면 팀의 진입 제어기가 실시간 rail pose를 받아 로봇을 파이프 위로 올리고 정렬 허용 오차를 확인한 뒤 열 주행과 복귀를 수행합니다.</p>
</section>
""",
    "cad-free-assembly": """<section>
<h2>시스템\u00a0구성도</h2>
<p>Reference RGB-D capture는 한 번만 찍습니다. 실행 중에는 segmentation으로 2D camera image에서 대상 영역을 찾고, grayscale로 바꾼 뒤 matching합니다.</p>
<figure class="arch"><img src="/assets/figures/cad-free-system.png" width="2600" height="1040" alt="CAD-free assembly 시스템. Reference RGB-D capture는 한 번만 찍습니다. 실행 중에는 segmentation으로 2D camera image에서 대상 영역을 찾고 grayscale로 바꿉니다. LightGlue가 그 keypoint를 reference image와 matching하고, essential-matrix RANSAC을 쓰는 epipolar filter가 two-view geometry에 맞지 않는 match를 지웁니다. Reference depth가 남은 match를 3D-2D match로 바꾸고, solvePnP와 RANSAC이 현재 camera frame 기준 부품의 metric 6D pose를 구합니다. Eye-to-hand calibration과 저장된 reference tool pose로 이어지는 transform chain이 robot motion에 쓸 목표 6D tool pose를 줍니다."></figure>
</section>
""",
    "bin-picking": """<section>
<h2>시스템\u00a0구성도</h2>
<p>요청마다 color, point, normal이 담긴 RGB-D frame 하나에서 시작합니다. Mask 안의 point는 downsampling하고 normal 방향으로 거른 뒤 PCA에 넣습니다. Reverse check가 각 fit을 양방향으로 평가합니다. 남긴 pose는 ROS action result로 돌아가고, robot motion은 로봇 쪽에서 처리합니다.</p>
<figure class="arch"><img src="/assets/figures/bin-picking-system.png" width="2640" height="1320" alt="CAD-based bin picking 시스템. RGB-D frame이 instance segmentation model로 들어가 object와 hole을 segment합니다. Hole mask를 object mask에서 뺀 뒤 object마다 mask 안의 point로 PCA 초기 pose를 구합니다. CAD mesh에서 hidden-point removal로 미리 만든 visible-surface template을 point-to-point ICP로 정렬하고, fit check로 pose 순위를 매깁니다. 남긴 pose는 eye-to-hand calibration으로 camera frame에서 robot base로 옮겨, robot motion에 쓸 ROS action result로 돌려줍니다."><figcaption>학습하는 것은 instance segmentation model 하나뿐입니다. Template은 object마다 offline으로 만들며, pick pose당 하나씩입니다.</figcaption></figure>
</section>
""",
    "strawberry-cultivation": """<section>
<h2>데이터 수집 및 SLAM\u00a0파이프라인</h2>
<p>손목에 GoPro를 장착한 휴대형 UMI 그리퍼로 작업 공간 매핑, 그리퍼 캘리브레이션, 작업별 사람 시연을 기록했습니다. 처리 전 카메라와 IMU 내부 파라미터를 캘리브레이션했습니다.</p>
<p>ORB-SLAM3 monocular-inertial 모드로 공유 작업 공간 지도를 먼저 생성한 뒤, 시연 영상을 배치 파이프라인에서 병렬 localization해 6-DoF trajectory를 복원했습니다.</p>
</section>
<section>
<h2>에피소드 필터링 및\u00a0데이터셋</h2>
<p>복원된 3D trajectory를 수동 검수하고 추적 끊김 구간을 분할한 뒤, 불량 trajectory 자동 필터링으로 잔여 이탈 데이터를 제거했습니다. 최종 학습 데이터셋에는 작업별 Wrist Camera 프레임·그리퍼 폭과 정렬된 6-DoF trajectory [[trajectories]]건이 포함됩니다.</p>
</section>
<section>
<h2>Diffusion Policy 구조 및\u00a0학습</h2>
<p>작업별 Diffusion Policy는 최근 Wrist Camera RGB 프레임과 로봇 상태(상대 포즈, 6D 회전 표현, gripper width)를 조건으로 받습니다. 사전학습된 vision encoder를 action denoising network와 함께 end-to-end로 학습하고, 반복적 DDIM denoising으로 미래 액션 시퀀스를 생성합니다.</p>
<figure class="arch"><img src="/assets/figures/strawberry-policy.png" width="2560" height="1010" alt="딸기 작업용 Diffusion Policy. Wrist Camera RGB 프레임이 end-to-end로 학습되는 사전학습 vision encoder를 거쳐 시각 특징이 되고, 정규화된 로봇 상태 이력과 함께 observation conditioning으로 결합됩니다. Action denoising network가 각 단계의 노이즈를 예측하면 DDIM scheduler가 초기 노이즈를 반복적으로 제거해 6-DoF 포즈와 gripper 액션 시퀀스를 생성하고 로봇 측 후처리 및 제어로 넘깁니다."></figure>
<p>모종 이식, 꽃 솎기, 런너 정리는 각 작업 데이터셋으로 개별 학습해 현장 시연에 적용했습니다.</p>
</section>
<section>
<h2>로봇 실차\u00a0적용</h2>
<p>세 작업 모두 전동 그리퍼와 손목 카메라를 장착한 6축 협동로봇 팔에서 [[ces]] 현장에 실시간 적용했습니다. 제어 주기마다 최신 Wrist Camera 프레임과 로봇 상태에서 미래 액션 시퀀스를 예측해 팀원이 담당한 로봇 측 후처리 및 모션 제어기로 전달합니다.</p>
</section>
""",
    "auto-labeling": """<section>
<h2>Auto-labeling\u00a0파이프라인</h2>
<p>정지 이미지 대화형 라벨링과 비디오 마스크 전파를 모두 지원합니다. 공유 vision encoder와 feature neck이 프레임당 한 번 특징을 추출하고, 정지 이미지에서는 video memory 추적 없이 프롬프트 기반 디코딩으로 클릭 입력을 마스크로 정교화합니다. 비디오에서는 기준 프레임 마스크를 동일한 track ID로 이후 프레임에 전파하며, 후속 프레임의 수정 사항을 새로운 conditioning 프레임으로 반영합니다.</p>
<figure class="arch"><img src="/assets/figures/auto-labeling-system.png" width="2600" height="1540" alt="Auto-labeling 시스템. 위쪽에서는 vision encoder와 feature neck이 프롬프트 기반 mask decoding으로 이어지고, memory bank를 쓰는 memory attention이 프레임 간 추적 대상을 전파한 뒤 후처리를 거쳐 COCO polygon과 RLE mask로 내보냅니다. 아래쪽에서는 완성된 라벨에 세 단계 캡션(object, relation, image caption)을 생성하고 불확실한 케이스는 두 번째 검토를 거쳐 어노테이션에 연결해 open-vocabulary 모델 업그레이드 학습에 활용합니다."><figcaption>프롬프트 기반 세그멘테이션과 비디오 추적이 후처리를 거쳐 COCO polygon과 RLE mask를 생성하며, 이후 세 단계 캡셔닝으로 이어집니다.</figcaption></figure>
<p>후처리 단계에서 객체·영역 간 겹침을 해소하고 노이즈 조각을 정리한 뒤 객체는 COCO polygon, 영역은 RLE mask로 저장합니다.</p>
</section>
<section>
<h2>경량 모델\u00a0증류</h2>
<p>Vision foundation model distillation으로 GPU [[distill_fps]] 속도의 [[distill_params]] 경량 student 모델을 직접 개발했습니다. Reference frame 마스크의 공간 정보를 압축·저장하고 memory attention으로 프레임 간 전파하며, teacher feature를 이미지→비디오 두 단계로 증류 학습했습니다.</p>
</section>
<section>
<h2>추론 및 메모리\u00a0최적화</h2>
<p>이미지와 비디오 경로가 단일 vision encoder·neck을 공유하고 클릭 간 이미지 feature를 캐싱하며, GPU 추론과 CPU 후처리를 분리해 운영합니다. 비디오 경로의 메모리와 전송 병목을 해소하기 위해 모델 모듈을 TensorRT FP16 엔진으로 변환하고 CPU-GPU 전송과 메모리 offload 최적화를 적용했습니다.</p>
</section>
<section>
<h2>과수원 주행 데이터\u00a0확보</h2>
<p>QGIS 분석과 현장 실측으로 과수원 [[orchards]]곳을 섭외해 주행 데이터 [[orchard_minutes]]분을 확보했고, 장애물·주행 가능 영역 시나리오 [[scenarios]]종을 작성했습니다.</p>
</section>
<section>
<h2>세 단계\u00a0캡셔닝</h2>
<p>검증된 instance 마스크에 오픈웨이트 vision-language 모델로 세 층의 캡션(객체 캡션, 장면 맥락 관계 캡션, 전체 이미지 캡션)을 생성하고, 불확실한 케이스는 두 번째 검토를 거쳐 어노테이션에 연결해 <a href="/ko/projects/language-distilled-segmentation.html">open-vocabulary VLM</a> 업그레이드 학습에 활용했습니다.</p>
</section>
""",
}


PHOTO_LABELS = {}
