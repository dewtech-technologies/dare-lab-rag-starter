require_relative "boot"

# Boot only the Rails core (railties). This lab does NOT need a database, so we
# deliberately avoid requiring active_record / action_controller and friends —
# just enough Rails to get Zeitwerk autoloading of app/services running.
require "rails"

module RagLab
  class Application < Rails::Application
    config.load_defaults 7.1

    # Keep the app lightweight and predictable for the specs.
    config.eager_load = false

    # `app/services` is picked up as an autoload root automatically (Rails adds
    # every subdirectory of `app/`), so `app/services/rag/pipeline.rb` maps to
    # the constant `Rag::Pipeline` via Zeitwerk. Nothing else to configure.
  end
end
