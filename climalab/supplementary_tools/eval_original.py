#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from climalab.supplementary_tools.auxiliary_functions import *


def main():
    obs, sim = read_example_data()
    plot_historgram(obs, sim, "tas_hist_original.png")
    plot_qq(obs, sim, "tas_qq_original.png")


if __name__ == "__main__":
    main()
