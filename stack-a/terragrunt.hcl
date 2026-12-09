include "root" {
  path = find_in_parent_folders("root.hcl")
}

inputs = {
  var1 = "stack-a-1"
  var2 = "stack-a-2"
}