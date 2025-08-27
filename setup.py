from setuptools import setup, find_packages
package_name = 'turtle_nav'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/bringup.launch.py']),
        ('share/' + package_name + '/params', ['turtle_nav/params/default.yaml']),
        ('share/' + package_name + '/actions', ['turtle_nav/actions/GoToPose.action']),
        ('share/' + package_name + '/README.md', ['README.md']),
        ('share/' + package_name + '/LICENSE', ['LICENSE']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='Turtlesim waypoint navigation with custom action, TF2, params, tests.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'goto_action_server = turtle_nav.nodes.goto_action_server:main',
            'waypoint_client = turtle_nav.nodes.waypoint_client:main',
            'pose_tf_broadcaster = turtle_nav.nodes.pose_tf_broadcaster:main',
        ],
    },
)
