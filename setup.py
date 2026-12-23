
from setuptools import find_packages, setup

package_name = 'rov_motor_simulator'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Joyal Jose',
    maintainer_email='joyaljose0077@gmail.com',
    description='ROS 2 motor RPM controller and response simulator for underwater robotics.',
    license='Apache-2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'motor_controller = rov_motor_simulator.motor_controller:main',
        ],
    },
)

