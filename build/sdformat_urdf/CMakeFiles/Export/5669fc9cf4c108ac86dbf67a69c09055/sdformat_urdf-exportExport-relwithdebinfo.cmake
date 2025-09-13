#----------------------------------------------------------------
# Generated CMake target import file for configuration "RelWithDebInfo".
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "sdformat_urdf::sdformat_urdf" for configuration "RelWithDebInfo"
set_property(TARGET sdformat_urdf::sdformat_urdf APPEND PROPERTY IMPORTED_CONFIGURATIONS RELWITHDEBINFO)
set_target_properties(sdformat_urdf::sdformat_urdf PROPERTIES
  IMPORTED_LINK_DEPENDENT_LIBRARIES_RELWITHDEBINFO "rcutils::rcutils"
  IMPORTED_LOCATION_RELWITHDEBINFO "${_IMPORT_PREFIX}/lib/libsdformat_urdf.dylib"
  IMPORTED_SONAME_RELWITHDEBINFO "@rpath/libsdformat_urdf.dylib"
  )

list(APPEND _cmake_import_check_targets sdformat_urdf::sdformat_urdf )
list(APPEND _cmake_import_check_files_for_sdformat_urdf::sdformat_urdf "${_IMPORT_PREFIX}/lib/libsdformat_urdf.dylib" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
