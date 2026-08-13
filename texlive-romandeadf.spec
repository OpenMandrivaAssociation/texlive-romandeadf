%global tl_name romandeadf
%global tl_revision 79618
%global tl_version 2.1

Name:		texlive-%{tl_name}
Epoch:		1
Version:	%{tl_version}
Release:	%{tl_revision}.1
Summary:	Romande ADF fonts and LaTeX support
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/romandeadf
License:	lppl1.3c gpl2
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/romandeadf.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/romandeadf.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/romandeadf.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{version}

%description
Romande ADF is a serif font family with oldstyle figures, designed as a
substitute for Times, Tiffany or Caslon. The family currently includes
upright, italic and small-caps shapes in each of regular and demi-bold
weights and an italic script in regular. The support package renames the
fonts according to the Karl Berry fontname scheme and defines four
families. Two of these primarily provide access to the "standard" or
default characters while the "alternate" families support alternate
characters, additional ligatures and the long s. The included package
files provide access to these features in LaTeX as explained in the
documentation. The LaTeX support requires the nfssext-cfr and the
xkeyval packages.


%install -a
mkdir -p %{buildroot}%{_texmf_updmap_d}
cat > %{buildroot}%{_texmf_updmap_d}/%{tl_name} <<'TL_DROPIN_EOF'
# from romandeadf:
Map yrd.map
TL_DROPIN_EOF
