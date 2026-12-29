# Dodaje Runner/{język}.lproj/InfoPlist.strings do projektu Xcode jako wariant lokalizacji.
require 'xcodeproj'
proj = Xcodeproj::Project.open(ARGV[0])
target = proj.targets.find { |t| t.name == 'Runner' }
group = proj.main_group['Runner']
vg = group.new_variant_group('InfoPlist.strings')
%w[en pl de es hi fr ar uk].each { |l| r = vg.new_reference("#{l}.lproj/InfoPlist.strings"); r.name = l; r.last_known_file_type = 'text.plist.strings' }
target.resources_build_phase.add_file_reference(vg)
proj.root_object.known_regions = (proj.root_object.known_regions + %w[en pl de es hi fr ar uk Base]).uniq
proj.save
puts 'lproj dodane'
