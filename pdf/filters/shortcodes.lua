-- Pandoc Lua filter for the isolated PDF pipeline.
--
-- Hugo shortcodes are expanded by build.py into fenced divs, then converted
-- here into Typst helper calls defined in pdf/article.typ. Plain Markdown
-- images get root-relative paths and full-width sizing.

local function typst_string(value)
  return '"' .. tostring(value):gsub('\\', '\\\\'):gsub('"', '\\"') .. '"'
end

local function rewrite_path(src)
  if src:sub(1, 5) == "/pdf/" then
    return src
  end
  if src:sub(1, 1) == "/" and src:sub(1, 2) ~= "//" then
    return "/static" .. src
  end
  return src
end

local function write_inlines(inlines)
  local doc = pandoc.Pandoc({ pandoc.Plain(inlines) })
  return (pandoc.write(doc, "typst"):gsub("^%s+", ""):gsub("%s+$", ""))
end

local function write_blocks(blocks)
  local doc = pandoc.Pandoc(blocks)
  return (pandoc.write(doc, "typst"):gsub("^%s+", ""):gsub("%s+$", ""))
end

local function extract_span(block, class_name)
  if block.t ~= "Para" or #block.content ~= 1 then
    return nil
  end
  local first = block.content[1]
  if first.t == "Span" and first.classes:includes(class_name) then
    return write_inlines(first.content)
  end
  return nil
end

function Image(el)
  if not el.src or el.src == "" then
    io.stderr:write("pdf pipeline: ignoring image with empty src\n")
    return {}
  end
  el.src = rewrite_path(el.src)
  if not el.attr.attributes["width"] then
    el.attr.attributes["width"] = "100%"
  end
  return el
end

function Div(el)
  if el.classes:includes("pdf-callout") then
    local kind = el.attr.attributes["type"] or "note"
    local title = nil
    local body_blocks = {}

    for _, block in ipairs(el.content) do
      local found_title = extract_span(block, "pdf-callout-title")
      if found_title and title == nil then
        title = found_title
      else
        table.insert(body_blocks, block)
      end
    end

    local args = "kind: " .. typst_string(kind)
    if title then
      args = args .. ", title: [" .. title .. "]"
    end

    local call = "#pdf-callout(" .. args .. ")[\n" .. write_blocks(body_blocks) .. "\n]"
    return pandoc.RawBlock("typst", call)
  end

  if el.classes:includes("pdf-figure") then
    local attrs = el.attr.attributes
    local src = attrs["src"] or ""
    local link = attrs["link"]
    local title = nil
    local caption = nil
    local attribution = nil

    for _, block in ipairs(el.content) do
      title = title or extract_span(block, "pdf-figure-title")
      caption = caption or extract_span(block, "pdf-caption")
      attribution = attribution or extract_span(block, "pdf-attr")
    end

    local args = { typst_string(rewrite_path(src)) }
    if title then
      table.insert(args, "title: [" .. title .. "]")
    end
    if caption then
      table.insert(args, "caption: [" .. caption .. "]")
    end
    if attribution then
      table.insert(args, "attribution: [" .. attribution .. "]")
    end
    if link and link ~= "" then
      table.insert(args, "href: " .. typst_string(link))
    end

    local call = "#pdf-figure(" .. table.concat(args, ", ") .. ")"
    return pandoc.RawBlock("typst", call)
  end

  if el.classes:includes("pdf-cover") then
    local src = el.attr.attributes["src"] or ""
    return pandoc.RawBlock("typst", "#pdf-cover(" .. typst_string(rewrite_path(src)) .. ")")
  end

  if el.classes:includes("pdf-youtube") then
    local attrs = el.attr.attributes
    local id = el.attr.identifier
    if not id or id == "" then
      id = attrs["id"] or ""
    end
    local title = attrs["title"] or "YouTube video"
    local call = "#pdf-youtube(" .. typst_string(id) .. ", title: " .. typst_string(title) .. ")"
    return pandoc.RawBlock("typst", call)
  end

  return el
end
