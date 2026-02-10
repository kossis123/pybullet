from setuptools import find_packages, setup

package_name = 'pybullet_bridge'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
 
    zip_safe=True,
    maintainer='badassatron',
    maintainer_email='l8136844@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',

    entry_points={
        'console_scripts': [
            'node=pybullet_bridge.node:main',
            'car=pybullet_bridge.car:main',
            'jot=pybullet_bridge.joystick:main'
        ],
    },
)
