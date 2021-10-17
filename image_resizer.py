import os
from PIL import Image
import logging

SrcImgDir = 'src_img'
DstImgDir = 'images'
scaling_ratio = 4

outJsnFN = 'images.json'
url_header = 'https://raw.githubusercontent.com/wiki/yharuki/photograph/images/'

# Orientation タグ値にしたがった処理
# PIL における Rotate の角度は反時計回りが正
convert_image = {
    1: lambda img: img,
    2: lambda img: img.transpose(Image.FLIP_LEFT_RIGHT),                              # 左右反転
    3: lambda img: img.transpose(Image.ROTATE_180),                                   # 180度回転
    4: lambda img: img.transpose(Image.FLIP_TOP_BOTTOM),                              # 上下反転
    5: lambda img: img.transpose(Image.FLIP_LEFT_RIGHT).transpose(Pillow.ROTATE_90),  # 左右反転＆反時計回りに90度回転
    6: lambda img: img.transpose(Image.ROTATE_270),                                   # 反時計回りに270度回転
    7: lambda img: img.transpose(Image.FLIP_LEFT_RIGHT).transpose(Pillow.ROTATE_270), # 左右反転＆反時計回りに270度回転
    8: lambda img: img.transpose(Image.ROTATE_90),                                    # 反時計回りに90度回転
}

url_to_image = ''
files = os.listdir(SrcImgDir)
print("Processing.", end='', flush=True)
for i, file in enumerate(files):
    if i == len(files) - 1:
        url_to_image += '    "' + url_header + file + '"\n'
    else:
        url_to_image += '    "' + url_header + file + '",\n'
    print(".", end='', flush=True)

    file_path = os.path.join(SrcImgDir, file)
    img = Image.open(file_path)
    exif = img._getexif()
    orientation = exif.get(0x112, 1)

    new_img = convert_image[orientation](img)

    if new_img.width >= 1000 or new_img.height > 1000:
        img_resize = new_img.resize((new_img.width // scaling_ratio, new_img.height // scaling_ratio))
    else:
        img_resize = new_img
    img_resize.save(os.path.join(DstImgDir, file))

# print(url_to_image)
json_str =  '{\n'
json_str += '  "url_list": [\n'
json_str += url_to_image
json_str += '  ]\n'
json_str += '}\n'

f = open(outJsnFN, 'w', encoding='UTF-8')
f.write(json_str)
f.close() 

print("finished.") 
