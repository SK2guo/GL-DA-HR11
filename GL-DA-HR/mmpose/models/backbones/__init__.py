# Copyright (c) OpenMMLab. All rights reserved.
from .alexnet import AlexNet
from .cpm import CPM
from .csp_darknet import CSPDarknet
from .cspnext import CSPNeXt
from .dstformer import DSTFormer
from .hourglass import HourglassNet
from .hourglass_ae import HourglassAENet
from .hrformer import HRFormer
from .hrformerhda import HRFormerHDA

from .hrnet import HRNet
from .litehrnet import LiteHRNet
from .mobilenet_v2 import MobileNetV2
from .mobilenet_v3 import MobileNetV3
from .mspn import MSPN
from .pvt import PyramidVisionTransformer, PyramidVisionTransformerV2
from .regnet import RegNet
from .resnest import ResNeSt
from .resnet import ResNet, ResNetV1d
from .resnext import ResNeXt
from .rsn import RSN
from .scnet import SCNet
from .seresnet import SEResNet
from .seresnext import SEResNeXt
from .shufflenet_v1 import ShuffleNetV1
from .shufflenet_v2 import ShuffleNetV2
from .swin import SwinTransformer
from .tcn import TCN
from .v2v_net import V2VNet
from .vgg import VGG
from .vipnas_mbv3 import ViPNAS_MobileNetV3
from .vipnas_resnet import ViPNAS_ResNet

from .hrnet_stem_DA import HRNetWithDASTEM
from .hrnet_stem_DA48 import HRNetWithDASTEM48
from .hrnet_stem import HRNetWithStem
from .hrnet_DA import HRNetWithDA3
from .hrnet_DA48 import HRNetWithDA48
from .hrnet_stem_cbam32 import HRNetWithSTEMCBAM32
from .hrnet_stem_cbam48 import HRNetWithSTEMCBAM48
from .hrnet_print import HRNetPrint
from .hrnet_NewStem import HRNetWithNewStem

#from .vision_transformer import VisionTransformer
#from .vision_transformer_onelayer import VisionTransformer_onelayer
from .pvt_HDA import PyramidVisionTransformerHDA, PyramidVisionTransformerV2HDA


from .hrnet_32Stem_res import HRNetWithNewStem2
from .hrnet_32Stem_Sobel_res import HRNetWithNewStem3
from .hrnet_32Stem_Sobel_res_T import HRNetWithNewStem4

from .hrnet_48Stem_res import HRNet48WithNewStem2
from .hrnet_48Stem_Sobel_res import HRNet48WithNewStem3
from .hrnet_48Stem_Sobel_res_T import HRNet48WithNewStem4
from .hrnet_32stem4_DA256 import HRNetWithNewStem4DA256
from .hrnet_32stem4_DA384 import HRNetWithNewStem4DA384
from .hrnet_48stem4_DA256 import HRNet48WithNewStem4DA256
from .hrnet_48stem4_DA384 import HRNet48WithNewStem4DA384
from .hrnet_V import HRNetV








__all__ = [
    'AlexNet', 'HourglassNet', 'HourglassAENet', 'HRNet', 'MobileNetV2',
    'MobileNetV3', 'RegNet', 'ResNet', 'ResNetV1d', 'ResNeXt', 'SCNet',
    'SEResNet', 'SEResNeXt', 'ShuffleNetV1', 'ShuffleNetV2', 'CPM', 'RSN',
    'MSPN', 'ResNeSt', 'VGG', 'TCN', 'ViPNAS_ResNet', 'ViPNAS_MobileNetV3',
    'LiteHRNet', 'V2VNet', 'HRFormer', 'PyramidVisionTransformer',
    'PyramidVisionTransformerV2', 'SwinTransformer', 'DSTFormer', 'CSPDarknet',
    'CSPNeXt',
    'HRNetWithDASTEM', 'HRNetWithStem', 'HRNetWithDA3', 'HRNetWithDA48',
    'HRNetWithDASTEM48', 'HRNetWithSTEMCBAM48', 'HRNetWithSTEMCBAM32', 'HRNetPrint',
    'PyramidVisionTransformerHDA', 'PyramidVisionTransformerV2HDA',
    'HRFormerHDA' , 'HRNetWithNewStem',
    #'VisionTransformer', 'VisionTransformer_onelayer'
    'HRNetWithNewStem2', 'HRNetWithNewStem3', 'HRNetWithNewStem4','HRNetWithNewStem4DA256', 'HRNetWithNewStem4DA384',
    'HRNet48WithNewStem2', 'HRNet48WithNewStem3', 'HRNet48WithNewStem4', 'HRNet48WithNewStem4DA384', 'HRNet48WithNewStem4DA256',
    'HRNetV'

]
