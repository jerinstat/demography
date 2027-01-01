-- Turn fenced divs such as ::: {.formula data-latex=""} into LaTeX environments
-- (bookdown does this automatically; this filter is for the plain-pandoc build).
local envs = {formula=true, note=true, india=true, caution=true, objectives=true, videos=true}
function Div(el)
  for _, c in ipairs(el.classes) do
    if envs[c] then
      table.insert(el.content, 1, pandoc.RawBlock('latex', '\\begin{' .. c .. '}'))
      table.insert(el.content, pandoc.RawBlock('latex', '\\end{' .. c .. '}'))
      return el.content
    end
  end
end
