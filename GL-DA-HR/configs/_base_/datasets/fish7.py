dataset_info = dict(
    dataset_name='fish7',
    paper_info=dict(
        author='gsk ',
        title='',
        container='',
        year='2024',
        homepage='',
    ),
    keypoint_info={
        0:
        dict(name='1',    id=0, color=[255,0,0], type='', swap=''),     #hongse
        1:
        dict(name='2',    id=1, color=[0,255,0], type='', swap=''),     #lvse
        2:
        dict(name='3',    id=2, color=[0,255,0], type='', swap=''),     #lanse
        3:
        dict(name='4',    id=3, color=[255,255,0], type='', swap=''),   #huangse
        4:
        dict(name='5',    id=4, color=[0,255,255], type='', swap=''),   #qingse
        5:
        dict(name='6',    id=5, color=[128,0,128], type='', swap=''),   #zise
        6:
        dict(name='7',    id=6, color=[255,165,0], type='', swap='')    #chengse
    },


    skeleton_info={
        0:
        dict(link=('1', '2'), id=0, color=[51, 153, 255]),
        1:
        dict(link=('2', '3'), id=1, color=[51, 153, 255]),
        2:
        dict(link=('3', '4'), id=2, color=[51, 153, 255]),
        3:
        dict(link=('4', '5'), id=3, color=[51, 153, 255]),
        4:
        dict(link=('5', '6'), id=4, color=[51, 153, 255]),
        5:
        dict(link=('6', '7'), id=5, color=[51, 153, 255]),
        6:
        dict(link=('7', '1'), id=6, color=[51, 153, 255])
    },



    #skeleton_info={},
##"belly", "l-eye",   "r-eye",   "back", "t-tail",   "u-tail",  "l-tail"
    # skeleton_info={
    #     0:
    #     dict(link=('l-eye', 'belly'), id=0, color=[51, 153, 255]),
    #     1:
    #     dict(link=('belly', 'l-tail'), id=1, color=[51, 153, 255]),
    #     2:
    #     dict(link=('l-tail', 't-tail'), id=2, color=[51, 153, 255]),
    #     3:
    #     dict(link=('t-tail', 'u-tail'), id=3, color=[51, 153, 255]),
    #     4:
    #     dict(link=('u-tail', 'back'), id=4, color=[51, 153, 255]),
    #     5:
    #     dict(link=('back', 'l-eye'), id=5, color=[51, 153, 255]),
    #     6:
    #     dict(link=('l-eye', 'r-eye'), id=6, color=[51, 153, 255])
    # },
    #





    joint_weights=[1.0]*7,
    sigmas=[0.025, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025 ])