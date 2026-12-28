# Sourced by the test-*.sh files in this folder; not a test itself.
#
# section_after <anchor> <file> prints from the first line containing the
# anchor (fixed-string) to the next heading of the same or a higher level; any
# heading ends it when the anchor is not a heading. Headings inside a code
# fence do not count. Lines are joined with spaces so a markdown line-wrap
# can't hide a phrase. It prints nothing when the anchor is not found, which
# every caller must report as a failure.
section_after() {
  awk -v anchor="$1" '
    match($0, /^`+/) && RLENGTH >= 3 {
      if (!fence) fence = RLENGTH
      else if (RLENGTH >= fence && $0 ~ /^`+ *$/) fence = 0
    }
    { depth = (!fence && match($0, /^#+ /)) ? RLENGTH - 1 : 0 }
    found && depth && depth <= level { exit }
    !found && index($0, anchor) { found = 1; level = depth ? depth : 6 }
    found { print }
  ' "$2" | tr '\n' ' '
}
