import os
from glob import glob
from setuptools import setup, find_packages

package_name = 'skysentinals'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files = [
    # index + manifest
    ('share/ament_index/resource_index/packages',
        [f'resource/{package_name}']),
    (f'share/{package_name}', ['package.xml']),

    # all launch files, recursively
    (f'share/{package_name}/launch',
        [f for f in glob('launch/**/*.launch.py', recursive=True)]),

    # copy each model folder ------------------------------
    # copy each model folder ------------------------------
    (f'share/{package_name}/models/iris_with_standoffs',
        [f for f in glob('models/iris_with_standoffs/**/*', recursive=True) if os.path.isfile(f)]),
    (f'share/{package_name}/models/gimbal_small_3d',
        [f for f in glob('models/gimbal_small_3d/**/*', recursive=True) if os.path.isfile(f)]),
    (f'share/{package_name}/models/iris_with_spray_drone',
        [f for f in glob('models/iris_with_spray_drone/**/*', recursive=True) if os.path.isfile(f)]),
    ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='srimmanmaheswaran',
    maintainer_email='srimmanmaheswaran@todo.todo',
    description='SkySentinals package',
    license='TODO: License declaration',
    entry_points={'console_scripts': []},
)