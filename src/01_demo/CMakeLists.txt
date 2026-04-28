cmake_minimum_required(VERSION 3.8)
project(demo_01)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# 核心：安装所有资源到共享目录
install(DIRECTORY
  launch
  urdf
  worlds
  models
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
