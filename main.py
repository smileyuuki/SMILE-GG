from pos_app.pos import POSCli, POSApp


def main() -> None:
    cli = POSCli(POSApp.with_default_catalog())
    cli.run()


if __name__ == "__main__":
    main()
