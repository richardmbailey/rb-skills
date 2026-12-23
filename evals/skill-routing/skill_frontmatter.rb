# frozen_string_literal: true

require "yaml"

# Both metadata validation and matched routing must see the same YAML values.
module SkillFrontmatter
  def self.read(text)
    match = text.match(/\A---\s*\n(.*?)\n---\s*\n/m)
    raise ArgumentError, "missing or malformed YAML frontmatter" unless match

    metadata = YAML.safe_load(match[1], permitted_classes: [], aliases: false)
    raise ArgumentError, "frontmatter must be a mapping" unless metadata.is_a?(Hash)

    metadata
  rescue Psych::Exception => e
    raise ArgumentError, "invalid YAML: #{e.message.lines.first.strip}"
  end
end

# Read one catalogue per process. Only these two public fields leave the reader.
if $PROGRAM_NAME == __FILE__
  require "json"

  catalogue = JSON.parse($stdin.read).map do |path, text|
    begin
      metadata = SkillFrontmatter.read(text)
      %w[name description].each do |field|
        value = metadata[field]
        raise ArgumentError, "#{field} must be a non-empty string" unless value.is_a?(String) && !value.strip.empty?
      end
      metadata.slice("name", "description")
    rescue ArgumentError => e
      abort "#{path}: #{e.message}"
    end
  end
  puts JSON.generate(catalogue)
end
