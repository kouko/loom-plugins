# Sourced by the test-*.sh files in this folder that run git; not a test itself.
#
# Ignore the caller's git environment and config: an inherited GIT_DIR would
# send a fixture's writes into the caller's repository.
unset ${!GIT_@}
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
