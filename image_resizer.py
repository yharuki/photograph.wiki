import os
from PIL import Image
import logging

FromImgName = 'src_img'
ToImgName = 'images'
scaling_ratio = 4

outJsnFN = 'images.json'
url_header = 'https://raw.githubusercontent.com/wiki/yharuki/photograph/images/'

path_to_img = ''
files = os.listdir(FromImgName)
for i, file in enumerate(files):
    if i == len(files) - 1:
        path_to_img += '    "' + url_header + file + '"\n'
    else:
        path_to_img += '    "' + url_header + file + '",\n'
    print(path_to_img)
    img = Image.open(os.path.join(FromImgName, file))
    img_resize = img.resize((img.width // scaling_ratio, img.height // scaling_ratio))
    img_resize.save(os.path.join(ToImgName, file))

json_str =  '{\n'
json_str += '  "url_list": [\n'
json_str += path_to_img
json_str += '  ]\n'
json_str += '}\n'

f = open(outJsnFN, 'w', encoding='UTF-8')
f.write(json_str)
f.close() 
