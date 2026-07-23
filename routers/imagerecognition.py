import base64
import torch
from PIL import Image, ImageDraw, ImageFont
from flask import Flask, request, jsonify, render_template, send_file, Blueprint
import io
import cv2
import numpy as np
from ultralytics.utils.ops import non_max_suppression, scale_boxes
from yolov9_main.models.experimental import attempt_load
from yolov9_main.utils.torch_utils import select_device
import os

app = Flask(__name__)
imagerec = Blueprint("imagerec", __name__, url_prefix="/imagerec")

# 加载模型
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model = attempt_load('runs/train/exp9/weights/best.pt', device=device)
model.eval()

@imagerec.route('/image_recognition')
def image_recognition():
    return render_template('imagerecognition.html')


@imagerec.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'})

    file = request.files['file']
    image_bytes = file.read()  # 保存字节数据用于绘图
    image_pil = Image.open(io.BytesIO(image_bytes))

    # 原始图像处理（保持原始数据用于绘制）
    orig_image = np.array(image_pil)
    orig_image = cv2.cvtColor(orig_image, cv2.COLOR_RGB2BGR)
    h, w = orig_image.shape[:2]

    # 模型输入处理
    model_input = cv2.resize(orig_image, (640, 640))
    model_input = model_input / 255.0
    model_input = np.transpose(model_input, (2, 0, 1))
    model_input = np.expand_dims(model_input, axis=0)
    img_tensor = torch.from_numpy(model_input).float()

    # 前向传播
    pred = model(img_tensor)[0]
    pred = non_max_suppression(pred, 0.25, 0.45, nc=model.nc)

    # 修改绘制部分：使用PIL处理中文
    result_image = orig_image.copy()
    result_image = cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB)  # 转换颜色空间
    pil_image = Image.fromarray(result_image)
    draw = ImageDraw.Draw(pil_image)

    # 加载中文字体（需要确保服务器上有该字体文件）
    try:
        font = ImageFont.truetype('simhei.ttf', 20)  # 使用黑体，大小20
    except:
        font = ImageFont.load_default()  # 如果失败使用默认字体（可能不支持中文）

    classes = []
    confidences = []

    for det in pred:
        if det is not None and len(det):
            det[:, :4] = scale_boxes((640, 640), det[:, :4], (h, w)).cpu()
            for *xyxy, conf, cls in det:
                x1, y1, x2, y2 = map(int, xyxy)

                # 绘制边界框（改用PIL）
                draw.rectangle([x1, y1, x2, y2], outline=(0, 255, 0), width=2)

                # 绘制中文标签
                label = f'{model.names[int(cls)]} {conf:.2f}'
                draw.text((x1, y1 - 20), label, font=font, fill=(0, 255, 0))

                classes.append(model.names[int(cls)])
                confidences.append(conf.item())

    # 转换回OpenCV格式
    result_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

    # 转换为base64
    _, img_encoded = cv2.imencode('.jpg', result_image)
    img_base64 = base64.b64encode(img_encoded).decode('utf-8')

    # 返回结果
    if len(set(classes)) == 1:
        return jsonify({
            'class': classes[0],
            'max_confidence': max(confidences),
           # 'min_confidence': min(confidences),
            'result_image': img_base64
        })
    else:
        return jsonify({
            'error': '多个类被检测到！',
            'result_image': img_base64
        })

