#--------------------------------------------------------------------------------------------------
#
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Project      : FPGA Project Template
# Author       : wolfy-42
# Created      : 2026-10-13
#--------------------------------------------------------------------------------------------------
# Description  : Common helper procedures and console output formatting, sourced by buildproj_runme.tcl.
#--------------------------------------------------------------------------------------------------

#===============================================================================
# Common variables
#===============================================================================

# // green - 32
# // yellow - 33
# // blue - 34
# // magenta - 35
# // cyan - 36
# // lightgray - 37

# // \033[0m - is the default color for the console
# // \033[0;#m - is the color of the text, where # is one of the codes mentioned above
# // \033[1m - makes text bold
# // \033[1;#m - makes colored text bold**
# // \033[2;#m - colors text according to # but a bit darker
# // \033[4;#m - colors text in # and underlines
# // \033[7;#m - colors the background according to #
# // \033[9;#m - colors text and strikes it

#     static string colour_def = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0m"; // default consol colour
#     static string colour_tmp = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0m"; // temporary colour
#     static string colour_red = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;31m";
#     static string colour_dred = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;31m";
#     static string colour_green = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;32m";
#     static string colour_dgreen = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;32m"; // dark green
#     static string colour_yellow = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;33m"; // yellow
#     static string colour_blue = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;34m";
#     static string colour_dblue = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;34m";  // dark blue
#     static string colour_cyan = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;36m";
#     static string colour_dcyan = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;36m";
#     static string colour_purple = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;35m";
#     static string colour_dpurple = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;35m";
#     static string colour_brown = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;33m";
#     static string colour_dbrown = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[0;33m";
#     static string colour_bold = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;1m";
#     static string colour_inverse = (`CMD_ARG_COLOUR == 0) ? "" :  "\033[1;7m";

# set debug message colour to gray 
global DEBUG_COLOUR1
set DEBUG_COLOUR1 "\033\[0;37m"
# set debug message colour to light gray
global DEBUG_COLOUR2
set DEBUG_COLOUR2 "\033\[2;37m"

# set message colour to red
global RED_COLOUR
set RED_COLOUR "\033\[1;31m"
# set message colour to green
global GREEN_COLOUR
set GREEN_COLOUR "\033\[1;32m"
# set message colour to yellow
global YELLOW_COLOUR
set YELLOW_COLOUR "\033\[0;33m"
# set message colour to blue
global BLUE_COLOUR
set BLUE_COLOUR "\033\[0;34m"

# set debug colour to default
global DEBUG_COLOUR_RESET
set DEBUG_COLOUR_RESET "\033\[0m"

# debug message print
proc puts_debug1 {msg} {
    if { ($::CMD_ARG_DEBUGMSG > 0) } {
        puts stdout "$::DEBUG_COLOUR1 $msg $::DEBUG_COLOUR_RESET";
    }
}
proc puts_debug2 {msg} {
    if { ($::CMD_ARG_DEBUGMSG > 0) } {
        puts stdout "$::DEBUG_COLOUR2 $msg $::DEBUG_COLOUR_RESET";
    }
}

# print in colour
proc putf {colour text_to_print} {
    puts stdout "$colour $text_to_print  $::DEBUG_COLOUR_RESET"
}