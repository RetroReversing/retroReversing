require "jekyll"

module RetroReversing
  class PostArchive < Jekyll::Generator
    safe true

    def generate(site)
      per_page = site.config.fetch("post_archive_page_size")
      # Match the post-playlist include so its offsets cover exactly these pages.
      post_count = site.pages.count do |page|
        page.data["layout"] == "post" && page.data["hidden"] != true && page.data["permalink"]
      end
      page_count = [(post_count + per_page - 1) / per_page, 1].max

      (1..page_count).each do |number|
        archive = Jekyll::PageWithoutAFile.new(site, site.source, archive_path(number), "index.html")
        archive.data.merge!(
          "layout" => "post-archive",
          "title" => number == 1 ? "Post archive" : "Post archive - Page #{number}",
          "hidden" => true,
          "archive_page" => number,
          "archive_pages" => page_count,
          "archive_offset" => (number - 1) * per_page
        )
        archive.data["archive_previous"] = archive_path(number - 1) if number > 1
        archive.data["archive_next"] = archive_path(number + 1) if number < page_count
        site.pages << archive
      end
    end

    private

    def archive_path(number)
      number == 1 ? "posts/" : "posts/page/#{number}/"
    end
  end
end
