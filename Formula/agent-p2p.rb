class AgentP2p < Formula
  desc "Peer-to-peer rooms for coding agents"
  homepage "https://github.com/telchine/agent-p2p"
  version "0.1.0"
  if OS.mac?
    if Hardware::CPU.arm?
      url "https://github.com/telchine/agent-p2p/releases/download/v0.1.0/agent-p2p-aarch64-apple-darwin.tar.xz"
      sha256 "1b994a3a8b7af766ca73cea08ac573692480dac35517bbe172610a85b880dc5d"
    end
    if Hardware::CPU.intel?
      url "https://github.com/telchine/agent-p2p/releases/download/v0.1.0/agent-p2p-x86_64-apple-darwin.tar.xz"
      sha256 "03535d6bcace2f5f43aa6998036b748ae8cd279318749b5b6f232591a733d9bc"
    end
  end
  if OS.linux?
    if Hardware::CPU.arm?
      url "https://github.com/telchine/agent-p2p/releases/download/v0.1.0/agent-p2p-aarch64-unknown-linux-gnu.tar.xz"
      sha256 "6d4c0c23302f57428e3cec48664eb8d7cfd99d4490043b24cd30a1622bbbaa12"
    end
    if Hardware::CPU.intel?
      url "https://github.com/telchine/agent-p2p/releases/download/v0.1.0/agent-p2p-x86_64-unknown-linux-gnu.tar.xz"
      sha256 "8ab5c455c4e1ce0a0af5b25abe4d83f3453aa725162e6a96ec7ee0a84aa7d0a6"
    end
  end
  license "MIT"

  BINARY_ALIASES = {
    "aarch64-apple-darwin":      {},
    "aarch64-unknown-linux-gnu": {},
    "x86_64-apple-darwin":       {},
    "x86_64-unknown-linux-gnu":  {},
  }.freeze

  def target_triple
    cpu = Hardware::CPU.arm? ? "aarch64" : "x86_64"
    os = OS.mac? ? "apple-darwin" : "unknown-linux-gnu"

    "#{cpu}-#{os}"
  end

  def install_binary_aliases!
    BINARY_ALIASES[target_triple.to_sym].each do |source, dests|
      dests.each do |dest|
        bin.install_symlink bin/source.to_s => dest
      end
    end
  end

  def install
    if OS.mac? && Hardware::CPU.arm?
      bin.install "agent-p2p"
    end
    if OS.mac? && Hardware::CPU.intel?
      bin.install "agent-p2p"
    end
    if OS.linux? && Hardware::CPU.arm?
      bin.install "agent-p2p"
    end
    if OS.linux? && Hardware::CPU.intel?
      bin.install "agent-p2p"
    end

    install_binary_aliases!

    # Homebrew will automatically install these, so we don't need to do that
    doc_files = Dir["README.*", "readme.*", "LICENSE", "LICENSE.*", "CHANGELOG.*"]
    leftover_contents = Dir["*"] - doc_files

    # Install any leftover files in pkgshare; these are probably config or
    # sample files.
    pkgshare.install(*leftover_contents) unless leftover_contents.empty?
  end
end
