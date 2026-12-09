dependency "stack_a" {
  config_path = "../stack-a"
}

inputs = {
  var1 = dependency.stack_a.outputs.var1
  var2 = "stack-b-2"
}