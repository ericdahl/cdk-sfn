#!/usr/bin/env python3

from aws_cdk import App

from sfn.sfn_stack import SfnStack

app = App()

sfn_stack = SfnStack(app, "cdk-sfn")

app.synth()
