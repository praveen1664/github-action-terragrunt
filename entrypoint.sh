#!/bin/bash

set -e

TERRAGRUNT_CMD=$1

ls -la

tenv tf install $TERRAFORM_VERSION
tenv tg install $TERRAGRUNT_VERSION
tenv tm install $TERRAMATE_VERSION

git config --global --add safe.directory /github/workspace

python /main.py -r $PWD -c $TERRAGRUNT_CMD -d /