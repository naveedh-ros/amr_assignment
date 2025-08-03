from setuptools import find_packages, setup
import glob 

package_name = 'amr_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/urdf', glob.glob('urdf/*.xacro')),
        ('share/' + package_name + '/launch', glob.glob('launch/*.py')),
        ('share/' + package_name + '/rviz', glob.glob('rviz/*.rviz')),
        ('lib/' + package_name, ['scripts/amr_controller.py', 'scripts/fake_laser.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='naveedh',
    maintainer_email='723160@student.nitandhra.ac.in',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)
