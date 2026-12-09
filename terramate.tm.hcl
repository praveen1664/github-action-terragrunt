terramate {
  config {
    disable_safeguards = ["git-untracked"]
    git {
      default_remote = "origin"
      default_branch = "main"
    }
  }
}
